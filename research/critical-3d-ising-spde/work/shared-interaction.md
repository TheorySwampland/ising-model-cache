# Local quartic response and the relative time of two Langevin paths

Author derivation, 2026-11-30. Two independent [response paths](response-intersection.md) can visit many common sites in the original critical Ising model. The visits on the two paths may occur at different ages. This note determines the conditional mean sign of the native quartic at a visit, the correction when its two adjacent path segments share the local field, and a fluctuation–response identity for an actual intercopy magnetic perturbation. The four-leg overlap obtained by factoring those segments has order \(\chi_R^2/R^3\) on the relevant windows. Every bounded interval of relative ages carries only \(O_s(\chi_R/R^3)\) of that factorized mass. A Wick-subtracted experiment retains a signed one-layer fourth deficit after integration over long relative ages. Its lower amplitude uses the existing static estimate.

## The coefficient at a derivative visit

In a finite free box use the [site/edge diffusion](lattice-langevin.md). Put \(p_i=\ell_i\cdot z,\ v_i=\operatorname{sech}^2p_i,\ \lambda_i=|\ell_i|^2=s^2+\beta\deg(i)\), with \(s>1\) fixed. The local cubic force coefficient with restoring sign is
\[
 u(p)=-(\tanh)'''(p)=6\operatorname{sech}^4p-4\operatorname{sech}^2p.
\]
The ordinary stationary average of \(u\) is negative for large \(s\). An individual derivative visit multiplies the local measure by \(v_i\). After that weighting even the average conditional on all other *physical spins* is strictly positive. [Ordinary average and single-site density](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-instability.md)

To include the full environment, fix \(\sigma_{\ne i}\) and the projection of \(z\) perpendicular to \(\ell_i\). After integrating out \(\sigma_i\), the unweighted conditional density of \(p=p_i\) is proportional to \(\cosh(p)\exp[-(p-L)^2/(2\lambda_i)]\), where \(L=\beta\sum_{j\sim i}\sigma_j+h_i\) includes the physical external field. This follows directly by completing the square in all row coordinates in the joint law. Multiplication by \(v_i^m\), for \(m=1,2\), gives a conditional probability density \(\pi_{m,\lambda,L}\) proportional to \(\operatorname{sech}^{2m-1}(p)\exp[-(p-L)^2/(2\lambda)]\). Write \(\alpha_m=\int u(p)\pi_{m,\lambda,L}(p)\,dp\). Uniformly for bounded \(|L|\),
\[
 \alpha_1=\tfrac14+O(\lambda^{-1}),\qquad
 \alpha_2=\tfrac34+O(\lambda^{-1}).                                  \tag{1}
\]
Indeed \(I_m=\int \operatorname{sech}^{2m-1}(p)\,dp\) satisfies \(I_{m+1}/I_m=(2m-1)/(2m)\), by integration by parts. Removing the conditional Gaussian tilt in each numerator and denominator costs \(O(\lambda^{-1})\), using the integrable quadratic error against the hyperbolic secant. The limiting ratio \((6I_{m+2}-4I_{m+1})/I_m\) equals \((2m-1)^2/[2m(m+1)]\).

For \(m=1,2\), define the bounded primitive
\[
 B_m(p)=\pi_{m,\lambda,L}(p)^{-1}
       \int_{-\infty}^p (u(x)-\alpha_m)\pi_{m,\lambda,L}(x)\,dx .
\]
Its supremum is bounded uniformly for \(\lambda\ge1\) and bounded \(|L|\). On either tail the logarithmic derivative of the density points inward with magnitude bounded away from zero. The integral can be written from the nearer tail by centering. On the remaining fixed interval the density is bounded below uniformly. Thus every nonnegative smooth weight \(H(z)\) with sufficient integrability satisfies the exact conditional identity, subsequently averaged over the original joint law,
\[
 \mathbb E[v_i^m u(p_i) H]
  =\mathbb E[v_i^m\alpha_m H]
  -\mathbb E\!\left[v_i^m B_m(p_i)\,
              \lambda_i^{-1}\ell_i\cdot\nabla H\right].               \tag{2}
\]
The derivative holds the complementary Gaussian coordinates fixed. Bounded differentiable cylinder tests suffice, followed by truncation whenever both sides are integrable. On a collection of pairwise nonadjacent sites the columns \(\ell_i\) are orthogonal. Conditional on the remaining spins and the orthogonal Gaussian complement, the simultaneous \(v_i^{m_i}\)-weighted coordinates are independent, with these same individual laws for \(m_i\in\{1,2\}\). In particular the probability that the sum of \(u(p_i)\) falls below \(|S|/8\) is at most \(e^{-c|S|}\) for sufficiently large fixed \(s\), by the uniform boundedness of \(u\) and (1).

There is a specific adjacent-segment correction in (2). If \(C_a=c_a\cdot z\) and \(P_t\) is the ordinary scalar diffusion semigroup, write
\[
 j_i^a(t,z)=\ell_i\cdot\nabla P_t C_a(z)\ge0.
\]
Mark an occurrence of \(i\) on a response path from \(a\) to \(b\) and allow every occurrence to be counted. If the times on the two sides of this visit are \(t,t'\), its density is \(\mathbb E[v_i j_i^a(t,z)j_i^b(t',z)]\,dt\,dt'\). Reversibility and the Markov property split the two sides conditional on the field at the insertion. This also follows by differentiating the positive Duhamel series with respect to a multiplier on visits to \(i\). In (2), \(H=j_i^a j_i^b\) is precisely the additional weight for this cut. Consequently (1) supplies a positive signed *local* term for the original drift, while (2) keeps the derivative of the adjoining segments. Both signs of \(u\) can actually be selected at common sites by prescribing the two fields in separate intervals in the [independent-path experiment](response-intersection.md).

## A local noise coupling and its lag sum rule

Work at zero field. Take \(0\le r_i\le1\), \(b_*=s^2+12\beta\), \(|e|<1\). Couple two copies with their original drifts and unit Brownian covariances on each copy, with cross quadratic covariation
\[
 d[W^1,(W^2)^\mathsf T]_t
 =\frac{e}{b_*}\sum_i r_i v_i(z^1_t)v_i(z^2_t)\ell_i\ell_i^\mathsf T\,dt .
 \tag{3}
\]
For example set the columns of \(A_k\) to \(b_*^{-1/2}\sqrt{r_i}\,v_i(z^k)\ell_i\). Each copy uses an independent Brownian input with coefficient \((I-|e|A_kA_k^\mathsf T)^{1/2}\) and a common input with coefficient \(\sqrt{|e|}A_k\), with sign \(\operatorname{sgn}e\) on the second common input. All coefficients are smooth for \(|e|<1\). The joint diffusion is uniformly elliptic in each finite box and its drift is \(-z\) plus a bounded term per coordinate, so it has a unique stationary law. Both marginals have the exact one-copy equilibrium. As \(e\to0\), tightness from the fixed marginals and convergence of the generators on a compact core imply convergence to the independent product law. Equivalently the semigroups converge on bounded-time compact tests by the Lipschitz SDE coupling at \(e=0\).

For centered smooth observables \(F,G\), put \(K_{F,G}^e(d)=\operatorname{Cov}(F(z^1_0),G(z^2_d))\). Define the one-sided functions
\[
 k_i^F(t)=\mathbb E[v_i\,\ell_i\cdot\nabla P_t F]\quad(t\ge0),\qquad
 k_i^F(t)=0\quad(t<0).
\]
The physical lag response and its integral obey
\[
 \begin{aligned}
 \left.\frac b2\partial_e K_{F,G}^e(d)\right|_{e=0}
     &=\sum_i r_i\int_{\mathbb R} k_i^F(t)k_i^G(t+d)\,dt,\\
 \frac b2\int_{\mathbb R}\left[\partial_e K_{F,G}^e(d)\right]_{e=0}\,dd
     &=\sum_i r_i\,\operatorname{Cov}(F,m_i)\operatorname{Cov}(G,m_i),
       \qquad m_i=\tanh(p_i),\qquad b=b_* .                           \tag{4}
 \end{aligned}
\]
One derivation uses the stationary martingale formula of [the Brownian coupling](coupled-noise.md). The marginal conditional expectations given the joint past are the corresponding \(P_t\)'s since the generator restricted to one copy equals the one-copy generator. The bracket of the two backward martingales contains (3) on their common time interval. Before letting \(e\to0\), its integrand in (4) is the joint expectation of the two local functions rather than their product. Its absolute sum is bounded by \(b_*\|\nabla P_tF\|_2\|\nabla P_{t+d}G\|_2\) on the overlapping times. This bound is independent of \(e\) and integrable by scalar energy dissipation. At each fixed time, fixed marginal moments and joint weak convergence justify factorization in the limit, including the polynomials below. For finite boxes the individual \(k_i\)'s are also absolutely integrable by the scalar spectral gap, with exponential bounds beyond time one. Finally \(\int k_i^F(t)\,dt=\operatorname{Cov}(F,m_i)\) by differentiation of \(\langle m_i,P_tF\rangle\), since \(\nabla m_i=v_i\ell_i\).

The right side of the lag sum is also the ordinary static derivative produced by adding true interlayer Ising couplings \(e r_i\sigma_i^1\sigma_i^2\) to two independent layers. Conditional on \(z^1,z^2\), the exact weight after integrating the spins is \(\prod_i\cosh(e r_i)[1+\tanh(e r_i)m_i^1m_i^2]\). Therefore (4) compares a relative-time dynamical measurement with a static response in the spin model. The equal-time stationary law in (3) for \(e\ne0\) need not coincide with that of the statically coupled layers.

## The loss paid for independent equal-age legs

For a nonnegative linear probe \(a_j\) let \(F_{ji}=(G a_j)_i\). Its local function \(k_i^{C_j}\) is nonnegative and has integral \(F_{ji}\), including coincident roots. Moreover,
\[
 \int_0^\infty\sum_i (k_i^{C_j}(t))^2dt
 \le b_* \int_0^\infty|\mathbb E\nabla P_t C_j|^2dt
 =\tfrac12 b_* A_{1,j}.                                               \tag{5}
\]
Here \(A_{1,j}\) is the variance of the first Wiener chaos in the one-copy causal solution. Positivity of \(j_i\) and \(v_i\le1\) permits moving the derivative expectation inside this bound. For a signed cubic \(F\) the bound with \(A_{1,j}\) replaced by \(\operatorname{Var}F\) follows directly by Cauchy–Schwarz and dissipation.

For four fixed positive magnetic probes on a common size-\(R\) scale, take a window \(Q_R\) where \(F_{ji}\asymp u_R=\sqrt{\chi_R/R^3}\) for all four sources, with \(|Q_R|\asymp R^3\). Such a window exists, for example, inside a plateau when the four probes coincide, and the [exterior construction](response-intersection.md) supplies separated examples on its records. Choose \(r_i=\mathbf1_{Q_R}F_{3i}F_{4i}\), with a fixed downward rescaling if needed for \(r_i\le1\). The lag measure in (4) for \(F=C_1,G=C_2\) is positive and has total mass comparable to \(J_R=\chi_R^2/R^3\). In contrast, the mass of *any interval* of lags of length \(L\) is at most
\[
 C_s L\,u_R^2\sqrt{A_{1,1}A_{1,2}}\le C_s L\,\frac{\chi_R}{R^3}.     \tag{6}
\]
Indeed (5) and time translation in \(L^2(dt)\) control every single lag in (4). Thus the normalized mass in such an interval is \(O_s(L/\chi_R)\) or smaller. Even when \(J_R\to\infty\), forcing an instantaneous independent-leg interaction at a bounded lag costs \(O_s(R^{-1})=o(d_R)\), since \(\chi_R\le CR^2\) and \(d_R=R^{-2/5}[\log(2+R)]^{-7/5}\).

To apply this distinction to two full independent paths, the two legs *of each path* must retain their common environment. For example at a cut define \(\rho_i(dz)=v_i(z)\rho(dz)/q_i,\ q_i=\rho v_i\). Then
\[
 \mathbb E[v_i j_i^1(t)j_i^2(t')]
 =\frac{k_i^{C_1}(t)k_i^{C_2}(t')}{q_i}
      +q_i\operatorname{Cov}_{\rho_i}\big(j_i^1(t),j_i^2(t')\big).  \tag{7}
\]
For fixed \(s\), the \(q_i\)'s are bounded above and below by positive constants uniformly in the free boxes, by the one-site Gaussian mixture. On two paths replace **both** cut intensities by the first term of (7), integrate the two other legs without a time constraint, and constrain the ages of one leg from each path to differ in an interval of length \(L\). The resulting four-leg contribution in \(Q_R\) is bounded in exactly the order (6), with the corresponding source labels and the bounded factors \(1/q_i^2\). Hence any bounded-lag contribution of order \(d_R\) in the full cut law must involve the environment covariance in (7). The estimate does not bound that covariance. The common-site theorem counts full records with unrestricted relative ages.

## A signed nonlinear interlayer response

Let \(a\) be the fixed physical probe, \(Y=a\cdot\sigma\), \(C=C_a\), and choose a fixed nonnegative source \(a_4\) positive on a neighborhood of the support of \(a\), using the same variance normalization. Take \(Q_R\) to be a fixed scaled box containing the support of \(a\) on which the fourth source has a positive plateau. Put \(r_i=\mathbf1_{Q_R}/\chi_R\), \(F=C^3-3\operatorname{Var}(C)C,\ G=C_4\). The first observable is the Wick cubic with its actual zero-field variance. Its conditional expectation given all spins is \(Y^3-3\operatorname{Var}(Y)Y\), by the independent Gaussian readout. Since \(\operatorname{Cov}(F,m_i)=\mathbb E[F\sigma_i]\), (4) gives the signed physical quantity
\[
 -\frac{b_*}{2}\int_{\mathbb R}
       \left.\partial_e K_{F,G}^e(d)\right|_{0}\,dd
  =\frac1{\chi_R}\sum_{i\in Q_R}
       [-\kappa_\mu(Y,Y,Y,\sigma_i)]F_{4i}
  \asymp_\varphi D_R .                                                \tag{8}
\]
Here and for the scale bounds first use the exact finite-box expressions, then exhaust free boxes at fixed \(R\). In \(Q_R\), \(F_{4i}\asymp u_R\) follows by summing the two-point function within the plateau and using fixed-ratio susceptibility comparison. Therefore the weights \(r_iF_{4i}\) dominate \(ca_i\) and are bounded by \(C/\sqrt{R^3\chi_R}\) on a bounded rescaled box. A finite sum of translates of the original positive probe dominates these weights. The positive fourth kernel and the fourth-root triangle inequality then bound its mixed cumulant above by \(C D_R\), and the pointwise domination gives the lower bound. This argument also deals with repeated spin roots. [Positive-probe transfer and original normalization](slow-force-response.md)

Each lag in (8) has absolute response \(O_s(1/\chi_R)\) by the signed version of (5) and bounded moments of \(C\). Along the scales \(D_R\ge c_\varphi d_R\), removing *any* interval of length \(k\chi_R d_R\) for a sufficiently small fixed \(k>0\) therefore leaves at least a fixed positive multiple of \(D_R\) in the signed expression (8). In particular the compensated nonlinear response occurs at diverging relative times even in the original physical normalization. The finite-box differentiation and time integration precede the exhaustion. The error for the omitted interval is uniform in the box. [Native floor and scales](langevin-response.md)

The sign in (8) also survives genuine finite interlayer couplings. Write \(M_\eta=\mathbb E_{\mu_\Lambda^{\otimes2}}\exp(\eta\sum_i r_i\sigma_i^1\sigma_i^2)\) and use a subscript \(\eta\) for the coupled two-layer Gibbs law. For every \(\eta\ge0\),
\[
 -\kappa_\eta(Y^1,Y^1,Y^1,Y_4^2)
 \ \ge\ \frac{\eta}{M_\eta^2}
        \sum_i r_i[-\kappa_0(Y,Y,Y,\sigma_i)]F_{4i}.                 \tag{9}
\]
Superscripts in (9) label the layer. To see this, use the positive two-current connection expression for the fourth deficit, with the first two roots in the first current, the third root and the fourth root in the second. Keep precisely one interlayer current unit, in the second current at \(i\), and no other interlayer units. The first-layer sources are then \((x_1,x_2)\) and \((x_3,i)\). Requiring their connection in that layer gives its own fourth deficit. The second layer has a sourceless and an \((i,x_4)\)-current, giving its two-point function. The unit costs \(\eta r_i\) and the two-current partition ratio is \(M_\eta^{-2}\). All discarded weights are positive. The marked-repetition form follows by adding separate ferromagnetic leaves to repeated labels and sending their couplings to infinity. Sum over the positive source coefficients. [Finite switching convention and marked labels](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md)

For \(G_{Q_R}\) restricted to the rung sites put \(K=G_{Q_R}/\chi_R\). Expansion in \(\eta\) and zero-field Wick domination of each replicated spin moment by the corresponding Gaussian moment give \(M_\eta\le\det(I-\eta^2 K^2)^{-1/2}\) when \(\eta\|K\|<1\). This follows by integrating the interaction of two independent Gaussian vectors with covariance \(G_{Q_R}\). In particular \(\|K\|\le C\) by the row sum, and \({\rm Tr}\,K^2\le C R^3\sum_{|z|\le C R}G(z)^2/\chi_R^2\). On the strict records with bounded bubble divided by \(J_R\), sufficiently small fixed \(\eta>0\) thus transfers \(c_\eta D_R\) to (9). On general SQ records one can take \(\eta=k/\sqrt{\log(2+R)}\) to obtain \(cD_R/\sqrt{\log(2+R)}\). The common fixed envelope and the control of the bubble outside a constant multiple of the record margin follow from the axial envelope and monotonicity. [Original record and bubble estimates](response-intersection.md)

For a finite check take each layer to be a two-site edge with \(\tanh\beta=0.4\), source weights \(a=(1,0.8),a_4=(0.5,1)\), rung rates \(r=(0.12,0.22)\), and \(\eta=0.6\). Direct enumeration of the sixteen configurations gives the negative interlayer cumulant \(0.97262241\), its slope at zero \(1.62374400\), and the right side of (9) \(0.94965128\).

## Physical contact through a common interlayer bond

An exact portion of a different signed observable uses the four *linear* legs themselves. Place sources \(1,2\) in layer one, \(3,4\) in layer two. Put arbitrary interlayer couplings \(J_i\ge0\) on \(i\in Q_R\), and let \(t_i=\tanh J_i\). Retain the even vertical-current background in both independent currents. Define
\[
 N(t)=\mathbb E_{\mu_\Lambda^{\otimes2}}\prod_{i\in Q_R}(1+t_i\sigma_i^1\sigma_i^2).
\]
The negative physical connected four-point function of these two layers is at least
\[
 P(t)=\frac{2}{N(t)^2}\sum_{i\in Q_R}t_i^2
                         F_{1i}F_{2i}F_{3i}F_{4i}.                    \tag{10}
\]
In the switching formula use the crossed source pairs \((1,3)\) and \((2,4)\). Keep exactly one **odd-multiplicity** vertical edge in each current, required to be the same site \(i\). Every other vertical edge in either current may carry any even multiplicity. In each layer the restricted first current connects its root to \(i\) and the restricted second current does likewise. They meet, hence fulfill the switching event for the negative fourth cumulant. Summing the vertical multiplicities gives \(\prod_j\cosh^2 J_j\) times \(t_i^2\). In the full two-current normalizer the same product factors off, leaving \(N(t)^2\). Thus \(P(t)\) is the exact mass of this particular sector. The formula extends by finite-volume continuity to \(t_i=1\), where the two physical spins at \(i\) are forced to coincide. In the two-dimer check with sources \(a,a\) and \(a_4,a_4\), the total negative cumulant is \(0.13948944\) and the same-rung sector (10) gives \(0.08575299\).

Take a small common window on the SQ records, with \(F_{ji}\asymp u_R\) on the window and \(G(i,j)\ge c u_R^2\) throughout. A fixed small box in the overlap of four positive plateaus works by the SQ lower bound within the axial margin. The same applies in an exterior window where the four covariances have the stated size. In the thermodynamic limit,
\[
                       \sup_{0\le t_i\le1}P(t)\le C u_R^2 .           \tag{11}
\]
Indeed the even-subset expansion gives \(N(t)\ge1+\sum_{i<j}t_it_jG(i,j)^2\). Write \(A=\sum_i t_i,\ B=\sum_i t_i^2\le A\). Hence \(P(t)\le C u_R^4B/[1+c u_R^4(A^2-B)]^2\). The cases \(A\le2\) and \(A>2\), using \(A^2-B\ge A^2/2\) in the latter, prove (11).

On strict records (11) is attained up to a fixed constant by **hard** spin identifications. Choose a random subset \(S\subset Q_R\) by independent sampling of probability \(k/\chi_R\), and take \(t_i=\mathbf1_{i\in S}\). Its size is comparable to \(u_R^{-2}\) with probability tending to one. Averaging first over the mask gives \(\mathbb E_S N(t)=\mathbb E\prod_{i\in Q_R}(1+(k/\chi_R)\sigma_i^1\sigma_i^2)\le M_k\). For small fixed \(k\), the determinant bound above makes this expectation uniformly finite. With probability at least \(1/2\) the size has the required order and \(N(t)\) is bounded by a fixed constant. Equation (10) then gives \(P(t)\ge c u_R^2\). On general SQ records reducing \(k\) by \(\sqrt{\log(2+R)}\) gives at least \(c u_R^2/\sqrt{\log(2+R)}\) by the same argument. The optimization in (11) is over genuine ferromagnetic couplings, including all hard identifications in this window. The normalized cost from the other possible odd edges is part of its proof.

The finite interactions in (9) and (10) change the two-layer spin law. All one-layer coefficients on their right, and the signs in (1)–(2), are measured on the prescribed original model. Although the asynchronous four-leg mass \(J_R\) can diverge, even the optimized single-common-odd-edge contribution to the actual signed two-layer moment is \(O(u_R^2)\). A uniform lower for the original Binder deficit still requires control of the signed shared-environment contribution or an independent scale-uniform bound on the compensated response in (8).
