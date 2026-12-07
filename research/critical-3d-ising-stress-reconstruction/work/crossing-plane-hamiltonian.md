# The row Hamiltonian across ordinary volume sources

Work in the critical free state with the [single-window normalization](../input/foundation.md), \(b=b(a)\), \(R=1/a\), and write \(t=x_0\) for a coordinate time. Put the cut \(\tau_a=(k+\tfrac12)a\) between two adjacent rows, with \(\tau_a\to\tau\). Let \(P=P_a\) be the positive stationary row transfer, normalized to have vacuum eigenvalue one, and \(H_a=-a^{-1}\log P\). Each reading below replaces the one transfer across this cut by \(P H_a^p\). There is no other time buffer unless specified. For every fixed product \(F_a=\prod_{i=1}^n X_a(f_i)\) of ordinary smooth compactly supported volume sources we obtain, on **every magnetically convergent sequence**,
\[
 \lim_a \langle{\cal H}_a(\tau_a) F_a\rangle
    = -\sum_i\int_{t>\tau} f_i(x)\,\partial_t m_i(x)\,dx .                 \tag{1}
\]
Here \(p=1\) and \(m_i\) is the smooth density of the moment with the \(i\)-th position pinned and all other slots smeared with their full profiles. The profiles may all cross the cut, coincide and change sign. In the convention \(\langle T(e(v))F\rangle=\int g\cdot v\), \(g=\sum f_i\nabla m_i\), the integral of \(T_{00}\) over the transverse plane is the negative of (1). This result identifies the normal charge of the whole plane. The spatial distribution of that charge on its open patches remains to be constructed.

## Replacing the logarithm in a crossing experiment

On a finite transverse section with stationary infinite time direction the insertion is the ordinary even function of two adjacent spin rows
\[
            {\cal H}^{(p)}_a(s,s')=(P H_a^p)(s,s')/P(s,s') .
\]
This entrywise quotient has the same value in the symmetric Perron representation and in the Markov representation. For \(p\ge1\) its mean is zero. Expand each ordinary magnetic field as the sum of its restrictions to the rows \(t\le ka\) and \(t\ge(k+1)a\). Write \(V_-,V_+\) for the conditional row vectors of the two resulting half-words, viewed from their respective endpoint rows, with reflection of the past understood. The reading is the sum over these assignments of \(\langle V_-,P H_a^p V_+\rangle\). The ordinary bulk sources have not been changed. At fixed mesh the multiplier \(\lambda(-a^{-1}\log\lambda)^p\) extends continuously by zero at zero. Polynomial approximation in \(P\) gives the infinite-section reading: each monomial with the initial step present is an ordinary magnetic experiment with additional gap, including the original one. Polynomials vanishing at zero are dense in continuous multipliers vanishing there. The half-word norms are bounded by their Euclidean \(L^2\) norms by conditional Jensen and by the magnetic pairing estimate on the infinite-volume positive envelopes, uniformly in free-section exhaustion. This is the [stationary slab transfer](slab-generator.md). No bounded infinite-area likelihood ratio is required.

Compare the \(p=1\) insertion with \(P(I-P)/a\), **at the same cut**. In a term with occupied halves mark the closest slot on each side, deciding equal-time ties by slot index in the original product. Fix their inward depths \(u,v\ge0\) in rows from the endpoint rows. All other slots then have independently clipped profiles, with strict or weak time inequalities according to the tie rule. At the two marked rows use the sharp trace \(S_R(h)=bR\sum_z h(az)\sigma_z\), with the factor \(a\) for each marked time sum retained outside. The intervening transfer has exactly \(m=1+u+v\) steps. Each of the two row preparations has norm bounded by \(C_F R/\sqrt{\chi_R}\). Indeed the clipped volume variables have bounded \(L^q\) norms for each fixed finite \(q\) by absolute magnetic pairings and a compact positive smooth envelope. For the row variable the infrared ceiling \(G(0,z)\le C/(1+|z|)\), the \(O(R^2)\) sites in its support and the \(O(R)\) sum over partners give
\[
             \|S_R(h)\|_2^2\le C b^2 R^5\le C R^2/\chi_R .
\]
The even-moment pairing bound gives the corresponding \(L^q\) bounds, and Hölder and conditional Jensen give the row-vector estimate including all other slots. These are polynomial-in-mesh estimates, independent of a surface selector. Empty-side terms vanish on the vacuum.

For \(s=-\log\lambda\), \(0\le s-(1-e^{-s})\le s^2/2\). Hence the norm of the multiplier at this separation is bounded by \(C/(a m^2)\). Only \(O_F(R)\) depths are possible on each occupied side when the cut stays in a fixed compact interval. Summation with the two marked factors \(a\), and the finite choices of slot indices, bounds the difference of the complete readings by
\[
       C_F\,\frac{R\log(2+R)}{\chi_R}=o(1).                            \tag{2}
\]
We use the actual three-dimensional susceptibility lower bound \(\chi_R\gtrsim R^{4/3}\) and the window comparison from [the sharp translation calculation](sharp-region-translation.md). No assumption on the strength of a possible magnetic contact has entered.

Extra transfer by one step across the cut moves the spin reads of *every* future slot one row forward. Thus the \(P(I-P)/a\) reading is \(a^{-1}\mathbb E[\prod X_i-\prod (X_i+Y_i)]\), where
\[
 Y_i=b\sum_{p_0\ge k+1} f_i(ap)(\sigma_{p+e_0}-\sigma_p).
\]
[Signed gradient Gaussian domination](rough-collar-shape.md#signed-increments-on-arbitrary-masks) gives \(\|Y_i\|_q\le C_{q,f_i}/\sqrt{\chi_R}\) even with this sharp cutoff. The terms of degree at least two in \(Y\) cost \(O_F(R/\chi_R)\) after division by \(a\). The linear terms are exactly minus the half-volume sums of \(f_i\) times the forward difference quotient of \(m_{a,i}\). The [smooth pinned-moment convergence](time-analytic-force.md#local-force-before-taking-a-primitive) on the given magnetic sequence and ordinary Riemann summation prove (1), uniformly for cuts in compact time intervals with the right hand side evaluated at the moving cut. In particular differentiating the *limiting* plane reading in its position gives the plane integral of \(g_0\).

## Which contact disappears with a positive gap

Let the covariance of the limiting field be \(K(x)\,dx+c\delta_0\). Denote the original reading by \(L_a\) and the same reading with \(d=\lfloor\delta/a\rfloor\) extra powers of \(P\) at the cut by \(L_{a,\delta}\). Then
\[
 \lim_a L_a-\lim_{\delta\downarrow0}\lim_a L_{a,\delta}
 = c\sum_{i<j}\int_{\mathbb R^2} f_i(\tau,z) f_j(\tau,z)\,dz\;
                      \mathbb E\prod_{\ell\ne i,j} X(f_\ell).            \tag{3}
\]
All unmarked spectra and all remaining interacting magnetic moments on the right are those of the same tangent. In particular a pure white tangent would have zero positive-gap response and the full contact (3) at the original cut.

For a positive macroscopic gap \(h\), the underlying transfer moment is the ordinary continuum magnetic moment with the future half-profiles displaced together by \(h e_0\), summed over all half assignments. Indeed the absolute smooth-envelope moments of the native fields define bounded positive measures in the site positions, converging vaguely by smooth magnetic moment convergence and approximation by tensor products. Their one-position marginals on bounded boxes are dominated by a constant times volume in the limit, by the pinned positive-envelope bound. Hence the boundaries of the half-profiles are continuity sets even if there are diagonal magnetic contacts. For a fixed half assignment this also proves convergence of the Laplace transforms of the row cross spectral measures (one may include the single original step in the measures). Their total variations are bounded by the half-volume endpoint norms. Consequently \(\lim_a L_{a,\delta}\) is **minus** the derivative of the displaced continuum moment at \(h=\delta\). For detail use the energy variable \(E=-a^{-1}\log\lambda\) on \([0,\infty]\). All positive-time exponential tests converge by the displaced moment calculation and rounding, since \(\sup_E|e^{-hE}-e^{-h'E}|\to0\) at \(h>0\). Their span is dense among continuous functions vanishing at infinity. The multiplier \(Ee^{-\delta E}\) belongs to this class, and floor rounding tends to zero in its uniform norm.

Use the [Gibbs white-noise splitting](../input/foundation.md) \(X=Y+W_c\), with independent centered white \(W_c\) and a regular magnetic hierarchy for \(Y\). Expand a moment in disjoint white pairs and remaining \(Y\) slots. At \(h>0\) a white pair must be on the same side. A common translation cancels in its reading, and summing its two side choices gives exactly \(c\int f_i f_j\), independent of \(h\). Only the regular slots can therefore contribute to this derivative.

Here are details at \(h\downarrow0\) for a regular word. A moving profile in physical coordinates is \((f\,1_{t>\tau})(x-he_0)\). Its negative derivative consists of the future bulk profile \((\partial_t f)1_{t>\tau}\) and the surface density \(f(\tau,\cdot)\) translated by \(h e_0\). Both are tested with all the other clipped bulk profiles. The surface integral at a single marked position and all these volume integrals are continuous as the marked boundary and the masks move to \(h=0\). To see this first keep all point separations away from zero and use the continuous separated moment density and dominated convergence in the original translated variables. To remove the cutoff, the regular absolute density is bounded by a finite sum of products of \(K(x_i-x_j)\) on disjoint pair edges. There is at most one surface vertex. In the variables of the physical positions, an edge shorter than \(\rho\) in a matched pair costs at most \(\int_{B_\rho}K=o(1)\), integrating its bulk endpoint. For a short edge between different pairs, add that edge to the forest and use its indicator as weight. Root its component at the surface vertex if present; integrate other vertices along independent differences. This costs \(O(\rho^3)\) times compact \(L^1\) norms of \(K\). The estimates are uniform in surface offsets and clipping. The same bounds justify the derivative formula, either by smooth approximation of the moving half-profile or by one-slot differences integrated over its swept planes. Summing side choices for the other slots now restores their full smears. Integration by parts combines the marked bulk and surface terms into \(-\int_{t>\tau} f_i\partial_t m_i^Y\).

For the original zero-gap reading (1), expand the full pinned moments by the same white pairings. Terms whose marked slot is regular give the just-computed buffered limit. With \(i,j\) a marked white pair, their combined contribution is
\(-c\int_{t>\tau}\partial_t(f_i f_j)\,\mathbb E\prod_{\ell\ne i,j}X(f_\ell)\). Its lower boundary has the positive sign in (3). Counting each unordered pair once proves the formula.

For a real time-reflection-even \(f\) about \(\tau\), take the two slots equal, centering the sampled profile on the actual midpoint \(\tau_a\) by a vanishing translation. Write \(\mu_a\) for the energy spectral measure of \(P^{1/2}V_a(f_+)\) in the native row space. The original two mixed terms are identical, the same-side terms vanish, and (3) yields the positive energy-tail identity
\[
 \lim_{L\to\infty}\lim_a\int E(1-e^{-E/L})\,d\mu_a
                     ={c\over2}\int_{\mathbb R^2}f(\tau,z)^2\,dz.       \tag{4}
\]
Thus the contact is a first energy moment lost at frequencies escaping to infinity. Neither excluding nor exhibiting \(c>0\) in the actual critical model is needed for (1)–(4).

## The second power on the surface-integrable magnetic sequence

Now use the actual lattice selector of [native surface smears](regional-deformation-bracket.md#native-surface-smears), which bounds the normalized covariance on bounded boxes by \(C(|x-y|+a)^{-\gamma}\) for some \(\gamma<2\). This is stronger than merely assuming \(c=0\). Measure weights with \(|\lambda_a|(B(x,r))\le C(r+a)^2\) then converge in all mixed magnetic moments under weak convergence of the weights, including coincidences. On this sequence the replacement \(P H_a^2\) at the same cut has a finite **unscaled** limit for all the crossing words in (1).

Use the outward time coordinate \(u\ge0\) on each half, reflecting the past profiles. Write \(\Phi_+(f)\) for the half-volume field and \(\varphi(h)\) for the native limiting trace on its boundary. For a half-word \(F\), define a magnetic OS vector prepared on that half by
\[
 D(F)=\left[\sum_{i\in F}
 \big\{\varphi(f_i|_{u=0})+\Phi_+(\partial_u f_i)\big\}
                  \prod_{j\in F\setminus\{i\}}\Phi_+(f_j)\right],
 \qquad D(1)=0 .
\]
The \(P H_a^2\) reading converges to the sum over the original half assignments of \(\langle D(F_-),D(F_+)\rangle\), with the stationary past/future identification. This includes overlapping surface traces at the marked positions.

Indeed \(D_a(F)=(I-P)V_a(F)/a\) is the row preparation of the half-word minus its common one-step outward shift, divided by \(a\). Discrete summation by parts on one slot gives its nearest row trace plus a half-volume first backward difference of the profile on the later rows. Both satisfy the surface-weight bound. A telescoping expansion of the product replaces the marked factor by this derivative and leaves some other factors shifted by one step. The shifted and unshifted factors have the same limiting weights. Thus \(D_a(F)\) has all the stated reflected Gram limits, and the Euclidean \(L^2\) difference of its representing polynomial and its one-step shift tends to zero by the same joint convergence. Conditional Jensen gives \(\|(I-P)D_a(F)\|\to0\). The continuous multiplier
\[
 q(\lambda)=\frac{-\sqrt{\lambda}\log\lambda}{1-\lambda},
 \qquad q(0)=0,\quad q(1)=1
\]
therefore satisfies \(\|(q(P)-1)D_a(F)\|\to0\), by splitting the spectral interval at \(1-\epsilon\). Since \(q(P)D_a(F)=H_a P^{1/2}V_a(F)\), pairing the vectors proves the claim. The row preparations can vary with the mesh throughout.

## Two different planes with a crossing magnetic characteristic function

On the same surface selector take two parallel cuts \(\tau_a\to\tau<\sigma\leftarrow\sigma_a\) and insert the true \(P H_a\) on **both** cuts. An unchanged bounded characteristic observable \(e^{iX_a(f)}\) can cross both planes. Split the source into its left exterior, middle slab and right exterior restrictions \(f_L,f_M,f_R\); any finite set of real sources and characteristic parameters is covered by taking their real linear combination \(f\). Put
\[
 B_j=\varphi(f|_{\partial j})+\Phi_j(\partial_{u_j}f),
 \qquad j=L,R,
\]
where \(u_j\) is measured from that plane outwards into its exterior half. The actual two-plane limit for this characteristic observable is
\[
 \lim_a\langle{\cal H}_a(\tau_a){\cal H}_a(\sigma_a)e^{iX_a(f)}\rangle
               =-\mathbb E[B_L B_R\,e^{iX(f)}].                       \tag{6}
\]
Both sides are bilinear Euclidean readings, with complex conjugation of the prepared left observable in the bra convention. In particular the displayed negative sign is \(i^2\).

To see this, retain the middle bounded phase as a kernel between its first and last rows; it has operator norm at most one by stationary path Cauchy–Schwarz. Move both \(P H_a\) factors to their exterior vectors. The corresponding multiplier on \(D_a\) is now \(q_1(\lambda)=-\lambda\log\lambda/(1-\lambda)\), continuous on the closed interval and equal to one at one. For an exterior phase the one-step outward finite difference divided by \(a\) agrees in Euclidean \(L^2\), up to \(O_f(a)\), with \(i e^{iX_a(f_j)}\) times the one-slot trace-plus-volume difference above. This follows from the real phase Taylor estimate and the uniform fourth moment of that difference. One-step translation changes the last representing variable by \(o(1)\) in \(L^2\), using joint surface/volume convergence and uniform higher moments. The spectral concentration argument for \(D_a\) therefore replaces each exterior \(P H_a\) vector by the ordinary prepared finite difference with vanishing row-norm error, uniformly against the bounded middle kernel and the bounded norms of the opposite vectors. The remaining pairing is the original magnetic experiment with the two boundary derivative preparations. Centering all three pieces at their nearest endpoint rows may shift their supports by at most two lattice steps when the transfers across the cuts are absorbed. Joint convergence of surface and clipped volume weights identifies the same limit. Characteristic functions with the two unbounded magnetic marked factors pass by their higher moment bounds. These steps give (6), uniformly for characteristic parameters in fixed compact sets.

One can insert fixed magnetic polynomials entirely in the two exterior halves as well, differentiating each exterior preparation by the product rule above. Formula (6) is a joint characteristic-function measurement on the *unchanged* crossing source with two separated normal charges. Differentiating its limit to infer convergence of the native unbounded middle polynomials would require a further bound on those two-insertion readings.

## Ultraviolet powers for two crossing slots

The preceding second-power limit does not extend unchanged to arbitrary powers. For one bulk slot on each half on the same selector, put \(\epsilon_a=bR^2,\ s_a=a/\epsilon_a^2\), and write \(h_f(z)=f(\tau,z)\) on the cut. For each integer \(p\ge4\),
\[
 \frac{a^{p-2}}{\epsilon_a^2}\langle V_a(f_-),P H_a^p V_a(g_+)\rangle
 \ \longrightarrow\ \left(\int h_fh_g\right)
 \int_{[0,1]}\frac{\lambda(-\log\lambda)^p}
                   {(1-\lambda)^2(1-\lambda^2)}\,d\nu(\lambda).        \tag{5}
\]
The fixed native measure \(\nu\) and its strictly positive interior mass are given in [the native plane spectrum](native-plane-response.md). For two *full* ordinary slots one must add the reversed assignment, giving twice (5). The vacuum kills the two same-side assignments.

To prove (5) put \(w_p=\lambda(-\log\lambda)^p/(1-\lambda)^2\). Its continuous limits are taken at the endpoints. The left side is \(\epsilon_a^{-2}\langle D_a(f_-), w_p(P)D_a(g_+)\rangle\). For one slot the summation by parts above gives \(D_a=S_R(h_{a,f})+W_a\), where \(h_{a,f}\) is evaluated at the nearest row and \(W_a\) is the prepared half-volume with the discrete first derivative of \(f\) starting one row out. A second application of summation by parts to \(W_a\) gives \(\|(I-P)W_a\|=O(a)\), with \(\|W_a\|=O(1)\), by the same surface bound. Since \(w_p\le C_p(1-\lambda)^2\), the \(w_p^{1/2}\)-norm of this remainder is \(O(a)=o(\epsilon_a)\): \(a/\epsilon_a=\sqrt{a s_a}\to0\) by the infrared window ceiling \(s_a=O(1)\). For the two trace terms, the [sharp row spectral law](sharp-plane-logarithm.md#the-finite-time-spans-determine-a-positive-measure) says that the spectral pairings weighted by \(\epsilon_a^{-2}(1-\lambda^2)\) converge to \((\int h_fh_g)\nu\). The quotient \(w_p/(1-\lambda^2)\) is continuous on the closed interval. The nearest-row profiles tend smoothly to the boundary profiles; their errors in the weighted norm are bounded by their transverse \(L^\infty\) errors on a fixed support, by the one-step signed-gradient bound for the difference of the two reflected rows. This proves (5), including mixed signs. On the branch \(s_a\to0\) it also holds for \(p=3\): there \(w_3\le C(1-\lambda)\), so the squared weighted remainder is \(O(a)=o(\epsilon_a^2)\), and the quotient has a finite limit at one.

In particular a real pair \(f=g\) with nonzero trace has a strictly positive coefficient for \(p=4\); its unscaled fourth-power reading diverges as \(1/(a s_a)\). This obstruction already uses ordinary smooth volume sources and the true transfer logarithm. The finite normal Ward charge in (1), the second power on the selector, and the ultraviolet divergence of higher powers concern the same two-row plane insertion at its original normalization.
