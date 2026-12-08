# Translating the upper half of a nearest-neighbor cylinder

Consider a tangential slide by a displacement \(d\) across a plane normal to a lattice axis. In the nearest-neighbor model the entire statistical signal from any set of exterior magnetic probes passes through the spins on the two facing lattice rows. A Gaussian power-law magnetic tangent makes a quantitative prediction for how much of this signal is visible to finitely many near-parallel magnetic layers. At one nonzero tangential wave vector, the Coulomb field exhausts the signal in a single pair of layers. For a power covariance \(A|x|^{-2\Delta}\), \(1/2<\Delta<1\), each additional depth gives a strictly positive increment, at fixed physical depths as the number of intervening lattice layers diverges. The increment at fixed dimensionless geometry persists at every wavelength of this tangent. This gives a test of what the nearest-neighbor reduction onto complete rows would have to preserve in the proposed Gaussian endpoint.

## Exact native seam and its projection to magnetic observations

Work first on a finite transverse periodic section of the critical cubic cylinder, stationary in the normal direction. Translate every row above the central cut by the same integer tangential shift \(D\), leaving the lower half fixed. All interactions internal to the two halves are invariant. With a choice of shift sign the changed density relative to the original Gibbs law is
\[
 \exp\!\left\{\beta_c\sum_w\sigma_0(w)
       [\sigma_1(w-D)-\sigma_1(w)]\right\}.                              \tag{1}
\]
Indeed a permutation of the upper spins preserves counting measure and the partition function. The stationary endpoint factors in a finite window are translation invariant, so the same identity holds in stationary infinite time. This measurement changes only the nearest-neighbor bonds crossing a single cut. A full-plane shift is used; a cyclic permutation within a finite patch has extra lateral seams.

Fix two facing rows a positive distance from this cut, one on each side. Write \(A,B\) for their entire spin configurations, \(m\) for their lattice time separation, \(P\) for the stationary row Markov kernel and \(U_D\) for the row shift. For every experiment in the two exterior half-cylinders the changed law has density given, after projection to the experiment, by
\[
         L_D(A,B)=\frac{P^m(A,U_{-D}B)}{P^m(A,B)}.                     \tag{2}
\]
The native marginal is \(\pi(A)P^m(A,B)\). Given both rows, the law of the exterior is the product of its two one-sided conditional laws. The translated upper conditional law given the observed upper row is the original one, by translation covariance. This proves (2), including for probes in the endpoint rows. In particular the density on any finite data partition \(\mathcal A\) of the exterior is \(E[L_D\mid\mathcal A]\) under the native law. The increase of relative entropy when adding further exterior data is the increase for these projections of the same row likelihood. Equations (1) and (2) are the short-range inputs; they concern all the underlying row spins.

## Transverse magnetic modes and the entropy increments

Assume an actual contact-free Gaussian magnetic tangent with the above power covariance. The Gaussian hypothesis includes all mixed ordinary magnetic readings. No unitary conformal or stress assumption is needed. Fix \(k\ne0\) in the transverse plane. Use the two real quadratures of a magnetic wave packet around \(k\), written as one proper complex variable of variance one. The unit-variance normal-time covariance of this mode is
\[
  g(t)=\int_{|k|}^\infty e^{-|t|\omega}\,d\mu_k(\omega),\qquad
  d\mu_k(\omega)=
  \frac{(\omega^2-|k|^2)^{\Delta-3/2}d\omega}
       {\int_{|k|}^\infty(v^2-|k|^2)^{\Delta-3/2}dv}.                 \tag{3}
\]
To derive it, the three-dimensional Fourier covariance is proportional to
\((|k|^2+p_t^2)^{-\alpha}\) with \(\alpha=3/2-\Delta\in(1/2,1)\). Use its Stieltjes integral over resolvents with mass-squared density proportional to \(u^{-\alpha}\), Fourier invert in \(p_t\), and set \(\omega=\sqrt{|k|^2+u}\). Both ends of the normalizing integral are integrable. The Coulomb case \(\Delta=1/2\) has \(\mu_k=\delta_{|k|}\).

Take \(n\) layers on each side, at normal coordinates \(\pm(h+t_i)\), with \(h>0\), \(t_i=is\), \(i=0,\ldots,n-1\), \(s>0\). Denote the two complex vectors of observations by \(X,Y\). Their within-side covariance is \(S_{ij}=g(t_i-t_j)\) and their cross covariance is \(H_{ij}=g(2h+t_i+t_j)\). Sliding the upper half through \(d\) multiplies the cross covariance by a unit phase, with angle \(\theta=k\cdot d\) up to a common sign convention. The two within-side covariances are preserved. Let \(\lambda_1\ge\cdots\ge\lambda_n\) be the generalized eigenvalues of \((H,S)\). Whiten both vectors by \(S^{-1/2}\) and use the same unitary change of basis on both sides. In the resulting independent pairs, the upper variable conditioned on its lower partner \(x\) is a proper complex Gaussian of variance \(1-\lambda_j^2\) with mean \(\lambda_j x\) or \(e^{i\theta}\lambda_j x\). Hence the relative entropy between the slid and original joint magnetic readings, in either direction, equals
\[
       D_n(d)=2(1-\cos\theta)\sum_{j=1}^n\frac{\lambda_j^2}{1-\lambda_j^2}.
                                                                           \tag{4}
\]
The covariances of all observations together are strictly positive definite. For each fixed \(\omega>0\), the kernel \(e^{-\omega|t-u|}\) on distinct times has strictly positive innovations, as seen by successive Gaussian steps of variance \(1-e^{-2\omega \delta t}\). Mixing preserves strict positivity. In particular \(S>0\) and \(\lambda_j<1\). The cross matrix is a moment Gram matrix. More explicitly,
\[
 \det H=\frac{1}{n!}\int\prod_{i=1}^n e^{-2h\omega_i}d\mu_k(\omega_i)
               \prod_{i<j}(e^{-s\omega_i}-e^{-s\omega_j})^2.             \tag{5}
\]
This follows by expanding the square of the evaluation determinant. Thus \(\lambda_n>0\) whenever the support has at least \(n\) points. On adjoining a layer the old coefficient space is a subspace for the new generalized Rayleigh quotient \(c^* Hc/(c^*Sc)\); by the min-max principle each old ordered eigenvalue can only increase. If \(\theta\notin2\pi\mathbb Z\), (4) therefore gains strictly at every added depth under (3). One may instead place arbitrarily many equally spaced layers inside a fixed band of positive normal width, by using a nested finite grid of distinct depths. For arbitrary distinct depths the functions \(e^{-t_i\omega}\) are linearly independent on the interval support in (3) by analyticity, giving the same positive-definite Gram and interlacing argument. For Coulomb, \(H=q vv^*\) with \(q=e^{-2h|k|}\) and \(v_i=e^{-|k|t_i}=S_{i0}\), so the only nonzero eigenvalue is exactly \(q\) at every depth and (4) stays fixed.

Already three layers have an explicit gain. Retain just the facing pair \(X,Y\) and one deeper upper observation \(Z\) at distance \(s\) from \(Y\). Put \(q=g(2h),\ a=g(s),\ b=g(2h+s)\). The coefficient of \(X\) in the unslid regression of \(Z\) on \((X,Y)\) is \(c=(b-qa)/(1-q^2)\), and the residual variance is \(v=1-a^2-(b-qa)^2/(1-q^2)>0\). The slide multiplies this coefficient alone by \(e^{i\theta}\). The entropy gained by retaining \(Z\) is exactly
\[
                    2(1-\cos\theta)c^2/v .                              \tag{6}
\]
Here \(b-qa\) is the strictly positive covariance under \(\mu_k\) of \(e^{-2h\omega}\) and \(e^{-s\omega}\), with strictness whenever the measure is not a point mass. All quantities in (4)–(6) depend only on \(h|k|,s|k|,k\cdot d\) and \(\Delta\). For instance at \(\Delta=3/4\), \(2h|k|=s|k|=1\), the coefficient \(c^2/v\) in (6) is about \(0.0006364\). This number follows by evaluating (3), equivalently \(g(t)=2^{1-\nu}(|k|t)^\nu K_\nu(|k|t)/\Gamma(\nu)\), \(\nu=1-\Delta\). Strict positivity follows directly from the integral.

More generally, on a contact-free Gaussian Yukawa mixture with finite
variance of the sharp transverse magnetic smears, at each fixed \(k\ne0\)
the temporal mixture in (3) is the normalized pushforward of
\(d\eta(m)/(2\sqrt{|k|^2+m^2})\) under \(m\mapsto\sqrt{|k|^2+m^2}\).
Equation (6) then shows that equality of the three- and two-layer entropies
for a single nontrivial phase and a single pair of positive depths forces
the magnetic mass measure to be a point mass. Conversely one mass gives
equality for all such experiments. This comparison is made after the
same finite magnetic measurement limits as below.

One can detect the excess by a quadratic magnetic reading alone. Choose the phase convention in which \(E_d[Z\bar X]=e^{i\theta}b\), and put \(c'=(a-qb)/(1-q^2)\). The real observation
\[
                 V=\operatorname{Im}\{\bar X(Z-cX-c'Y)\}
\]
has conditional mean zero given \((X,Y)\) in the original Gaussian law and variance \(v/2\). Its mean in the slid law is \(c\sin\theta\), since \(b-c'q=c\). Thus the difference of the two true seam densities for opposite shifts pairs to \(2c\sin\theta\) on this measurement, in the compact-packet limits below. This uses only second moments for the signed reading.

## All magnetic depths and the loss at large gap

The limit over all magnetic layers at this momentum has an explicit operator. Use dimensionless units \(|k|=1\), and write \(H_0=h|k|\) for the half-gap. The unit-variance time process has Fourier density \(C_\alpha(1+p^2)^{-\alpha}\) with measure \(dp/(2\pi)\), where
\[
 C_\alpha=2\sqrt\pi\,\Gamma(\alpha)/\Gamma(\alpha-1/2).
\]
In ordinary Gaussian probability norm the entire history on either side is represented by a complex white-noise space \(L^2(0,\infty)\). Its magnetic layer at depth \(t\ge0\) is the vector
\[
 v_t(u)=\sqrt{C_\alpha}\,1_{u>t}
          (u-t)^{\alpha-1}e^{-(u-t)}/\Gamma(\alpha).
\]
Indeed the Fourier transform of the causal kernel is \((1+ip)^{-\alpha}\), giving the prescribed within-side covariance. These vectors have dense span. A function orthogonal to all of them is annihilated by the right-sided integral \(J^\alpha f(t)=\int_0^\infty v_0(s)f(t+s)ds/\sqrt{C_\alpha}\). Composing with the bounded right-sided integral \(J^{1-\alpha}\) gives \(J^1 f=0\) by the beta integral. Differentiating \(e^{-t}J^1 f(t)=\int_t^\infty e^{-u}f(u)du\) yields \(f=0\). The same argument works for Coulomb with \(\alpha=1\) directly.

The representing vector of the functional \(v_t\mapsto e^{-t\omega}\) is \(w_\omega(u)=(1+\omega)^\alpha e^{-\omega u}/\sqrt{C_\alpha}\), by direct integration. It gives the cross covariance on these two whole history spaces as the positive Hankel operator
\[
 \mathcal K_{H_0}=\int e^{-2H_0\omega}|w_\omega\rangle
                        \langle w_\omega|\,d\mu_1(\omega).
\]
In particular its integral kernel at \(u,v\ge0\) is
\[
 \frac{\sin(\pi\alpha)}{\pi}\int_1^\infty
  \left(\frac{\omega+1}{\omega-1}\right)^\alpha
                   e^{-(2H_0+u+v)\omega}d\omega .                        \tag{7}
\]
Here the normalized density in (3) equals \(C_\alpha\sin(\pi\alpha)
(\omega^2-1)^{-\alpha}/\pi\). The trace integral is finite for each \(H_0>0\) because \(\|w_\omega\|^2=(1+\omega)^{2\alpha}/(2\omega C_\alpha)\). At zero gap the positive cross form is bounded by the ordinary norm by Schwarz on the pairs of magnetic histories. Hence \(0\le\mathcal K_{H_0}\le e^{-2H_0}I\) by the positive Laplace representation, first on finite spans. Finite-depth canonical correlations are precisely eigenvalues of compressions of this operator. Taking layers dense on the entire half-line, these compressions converge to it in trace norm by density, continuity of \(t\mapsto v_t\), and finite-rank approximation. Relative entropy of the two full Gaussian magnetic histories at this momentum is therefore finite and given by
\[
      2(1-\cos\theta)\operatorname{Tr}
       [\mathcal K_{H_0}^2(1-\mathcal K_{H_0}^2)^{-1}].           \tag{8}
\]
Finite-dimensional cylinder bins generate the Gaussian histories, so this increasing limit is also their relative entropy as probability measures. The infinitely many positive magnetic contributions in (4) need not give infinite total information.

There is a sharp large-gap comparison. Since \(g(2H_0)=\int e^{-2H_0\omega}d\mu_1\), division by this scalar tilts the measure in (7) onto its lower endpoint \(\omega=1\) as \(H_0\to\infty\). The rank-one operators \(|w_\omega\rangle\langle w_\omega|\) are trace-norm continuous near one and have polynomial trace growth at infinity. The exponential tilt then gives trace-norm convergence of \(\mathcal K_{H_0}/g(2H_0)\) to \(|w_1\rangle\langle w_1|\): outside any neighborhood the exponentially small tail follows by lower bounding the denominator on a smaller endpoint interval. For \(\theta\notin2\pi\mathbb Z\), (4) for the facing layer and (8) give
\[
 \lim_{H_0\to\infty}\frac{D_{\rm all}(d)}{D_1(d)}
 =\|w_1\|^4
 =\left[\frac{2^{2\alpha-2}\Gamma(\alpha-1/2)}
              {\sqrt\pi\,\Gamma(\alpha)}\right]^2 .                      \tag{9}
\]
This is strictly greater than one for \(1/2<\alpha<1\): the unit vector \(v_0\) pairs to one with \(w_1\), and their shapes differ for \(\alpha\ne1\). At the endpoint \(\Delta=3/4\) the ratio is about \(1.39320\). Thus at large transverse momentum times gap both signals are small, but the fraction lost by observing only the two facing magnetic layers stays positive. Coulomb gives ratio one exactly.

## Finite native magnetic experiments

The single-momentum calculation is an iterated limit of compact measurements of (1). Multiply \(e^{ik\cdot w}\) by \(L^{-1}\psi(w/L)\), \(\psi\) a nonzero real smooth compact window on the transverse plane, and take real and imaginary parts. Replace each normal trace by a smooth one-sided probability bump of width \(\epsilon\) just outside the corresponding row. For each fixed experiment, choose original tori large enough for its finite spin sums to approximate the critical infinite-volume free state. This is possible at each fixed mesh by critical Gibbs-state uniqueness and exhaustion. For the translated readings it suffices to include the finitely shifted positions. The likelihood (1) stays the exact torus density. Send the magnetic mesh to zero along the given subsequence with \(aD\to d\), then \(\epsilon\downarrow0\), then \(L\uparrow\infty\). The indicated sharp continuum traces exist in mean square on transverse smooth tests because \(2\Delta<2\). In transverse Fourier variables the packet intensities concentrate at \(\pm k\) with vanishing overlap. The temporal covariance multiplier at \(k'\ne0\) is continuous, bounded by a multiple of \(|k'|^{2\Delta-2}\). Its integrable singularity at zero and the rapid tails of the window's Fourier transform give convergence of every entry, including the slide phase. Dividing by the limiting standard deviation gives exactly the proper complex Gaussian vectors used above.

For relative entropy perform these limits first on arbitrary fixed finite bins of the real quadratures with Gaussian-null boundaries. Their probabilities converge under both laws by magnetic moment convergence and Gaussian determinacy. Use bins with nonempty interiors, thus positive limiting probabilities. The finite-alphabet entropy and the increase between nested experiments then converge. Refining bounded grids and their tail cells generates the full Gaussian observations; relative entropy increases to its full value, finite in each fixed experiment by (4). Refining the bins on the old and new coordinates together therefore realizes the *difference* as a limit too. In particular any accuracy smaller than a fixed positive gain can be reached with one finite set of bins, fixed compact magnetic smears and all sufficiently fine meshes on the chosen tangent. This finite-resolution prescription prevents an exactly observed discrete weighted spin sum from encoding extra spins through its low-order digits. The relative entropy of the full infinite seam is never required.

Thus the independent magnetic responses in (4) are all projections of a single microscopic likelihood on a pair of complete separating rows. A proposed infrared description by a Gaussian row state with only \(m\) independent complex coordinates at this momentum on each side, and conditionally independent exterior Gaussian preparations, would force the cross covariance to factor through rank at most \(m\). Equation (5) with \(n=m+1\) rules this out for (3), including \(\Delta=3/4\). Quantitatively, after whitening these particular magnetic tests, the operator-norm error of any rank-\(m\) cross matrix is at least \(\lambda_{m+1}>0\). The nearest-neighbor Markov property alone supplies all microscopic row configurations in (2), whose number grows with the section. No uniform bound on their infrared magnetic rank or on a local stress norm follows from this experiment. The hypothesis of a Gaussian power tangent is stronger than knowing only the axial lower decay exponent \(p_*=3/2\). The motivating comparison and the separate plane prediction result are in the [shared short-range discussion](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md).
