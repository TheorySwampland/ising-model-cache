# A gap in the connected magnetic masses selects a Ward tangent

Use the [actual field normalizer and its bilateral dilation flow](../input/foundation.md). For a magnetic tangent \(\mu\), write \(c_\mu\delta+\int G_m\,d\eta_\mu(m)\) for its covariance. In one fixed separated four-ball experiment let \(E_\mu\) be the minimal measurable carrier of all signed vacuum-leg mass readings of the connected four-point function, and put \(\zeta_\mu=1_{E_\mu}\eta_\mu\). The [carrier construction](active-mass-tail.md) identifies it up to a covariance-null set. Its transport of an inactive vacuum-leg projection to every separated geometry shows that changing the four-ball experiment gives the same carrier: apply the transport in each direction. A Gaussian tangent has \(\zeta_\mu=0\). Set
\[
 S_\mu(t)=c_\mu+\int_{[0,\infty)}\frac{d\eta_\mu(m)}{t^2+m^2},
 \qquad V_\mu(R)=\mathbb E_\mu X(\psi(\cdot/R))^2 .
\]

Suppose along radii \(R_j\) a magnetic tangent has negligible connected mass in every fixed positive rescaled band, in the sense
\[
 \frac{\zeta_\mu([u/R_j,v/R_j])}
      {R_j^{-2} S_\mu(1/R_j)}\longrightarrow0
       \qquad(0<u<v<\infty).                                            \tag{1}
\]
Then **every** accumulation point of \(\mathcal R_{R_j}\mu\) is an actual Gaussian tangent of the original critical spins. Its [local native stress](native-contact-stress.md) gives the unit Ward identity on all smooth magnetic products, including contacts. There is no hypothesis on the passive mass spectrum, magnetic scaling exponent, white contact or high-mass asymptotic. The assertion selects a branch of the original model when (1) holds; it does not establish (1) for that model.

In particular, if \(\zeta_\mu((a_j,b_j))=0\) with \(b_j/a_j\to\infty\), take \(R_j=(a_jb_j)^{-1/2}\). This works for gaps receding in either direction. Even without any empty band, \(\int_{(0,1]} m^{-2}d\zeta_\mu<\infty\) implies (1) at all \(R\to\infty\): the numerator multiplied by \(R^2\) is bounded by \(v^2\int_{(0,v/R]}m^{-2}d\zeta_\mu=o(1)\), while \(S_\mu(1/R)\) stays bounded below. A massless atom is allowed. Another sufficient condition for *all* large-dilation limits to be Gaussian is that in a neighborhood of zero the positive active masses be contained in \(\{m_j\downarrow0\}\) with \(m_{j+1}/m_j\to0\), regardless of their weights. For this last statement the rescaled carrier may retain one positive atom.

## Transport across limits of laws

If \(\mu_i\to\nu\) are actual magnetic tangents, pass to any subsequence on which \(\zeta_{\mu_i}\) converges vaguely on \([0,\infty)\) to \(\zeta\). Then
\[
                         \zeta_\nu\ll\zeta\le\eta_\nu .                    \tag{2}
\]
Weak limits of active mass can become passive. No convergence in total variation of these restrictions is needed.

To check compactness, Fourier scaling of the fixed nonnegative unit window gives universal upper and lower comparisons
\[
                         V_\mu(R)\asymp_\psi R^3 S_\mu(1/R).             \tag{3}
\]
Indeed its regular integrand, after division by \(R^5\), is the integral of \(|\widehat\psi(k)|^2/(|k|^2+(Rm)^2)\) with Fourier measure \(d^3k/(2\pi)^3\). This lies between fixed positive multiples of \(1/(1+(Rm)^2)\): for the lower bound integrate on a fixed annulus on which the window transform is nonzero, and for the upper bound use integrability of \(|k|^{-2}\) near zero and Schwartz decay. The white term is exactly \(c_\mu R^3\|\psi\|_2^2\). At \(R=1\) the variance equals one, so the weighted total covariance masses are uniformly bounded. Every vague limit of \(\eta_{\mu_i}\) equals \(\eta_\nu\). For tests away from the pair diagonal the high-mass tail is uniformly exponentially small. Magnetic moment convergence then identifies the limiting Yukawa mixture, and Laplace uniqueness at positive separation identifies its mass measure, including a zero atom. Consequently every extracted \(\zeta\) as above satisfies \(\zeta\le\eta_\nu\).

For a fixed vacuum probe \(g\) and opposite triple \(\mathbf f\), write \(\sigma_i\) for their [signed connected reading](connected-mass-response.md#single-leg-resolution-by-mass). If \(g\) has mirror clearance \(h>0\), its one-field squared norm in each mass is \(c_g(m)\le C_ge^{-2hm}\) with respect to \(d\eta_{\mu_i}\), by the separated Yukawa formula. The squared norm of the vacuum-subtracted, pair-subtracted triple vector appearing in the connected reading is uniformly bounded by fixed native moments of order at most six. For every bounded Borel \(q\), reflection Schwarz and the carrier property give
\[
 \left|\int q\,d\sigma_i\right|^2
                \le C_{\mathbf f}\int |q(m)|^2 c_g(m)\,d\zeta_{\mu_i}(m).
                                                                         \tag{4}
\]
In particular \(\int e^{h'm}|d\sigma_i|\) is bounded uniformly for any \(0<h'<h\), by applying this bound to truncated signed weights. All even moments of \(\sigma_i\) converge to those of \(\sigma_{\nu,g,\mathbf f}\): \(m^{2k}\) is measured by replacing \(g\) by \(\Delta^k g\) in the separated connected magnetic moment. Uniform exponential integrability, tightness and uniqueness of the Fourier transform of the even extension therefore give weak convergence of these signed measures. For smooth compact \(q\), pass to the limit in (4), using continuity of \(c_g\). Density of these test functions in the corresponding weighted \(L^2\) and uniqueness of measures give \(\sigma_{\nu,g,\mathbf f}\ll\zeta\). The countable dense-probe construction of the minimal carrier now proves the absolute continuity in (2).

Under the actual normalized dilation \(\mu_R=\mathcal R_R\mu\) the mass variable moves to \(Rm\), and both \(\eta_\mu\) and \(\zeta_\mu\) acquire the multiplier \(R^5/V_\mu(R)\) in that pushforward. For the covariance this follows by rescaling \(G_m(Rx)=R^{-1}G_{Rm}(x)\). For the carrier use the same change of variables in the vacuum-leg spectral projections and the independence of the four-ball geometry proved above. Thus (1) and (3) imply that each vague limit of \(\zeta_{\mu_{R_j}}\) is supported at zero. By (2) the limiting connected spectrum is also supported there; the [finite connected mass theorem](connected-mass-response.md#a-finite-connected-mass-family-forces-wick-factorization) gives Gaussianity. For the superlacunary case any fixed positive normalized mass band contains at most one mass eventually. A vague limit cannot have two positive support points, since testing in disjoint relatively compact neighborhoods of both would require two masses in the same band. It may additionally charge zero, which still gives finite connected support. Compactness and invariance of the native tangent family make all these dilation limits actual subsequences with the original window normalization.

## Active mass in an interacting return

Suppose \(\mathcal R_{R_j}\mu\to\nu\) is non-Gaussian. Choose any finite set of disjoint open intervals \(I_l\) with compact closure in \((0,\infty)\) and \(\zeta_\nu(I_l)>0\). For each there is a fixed smooth weight \(q_l\) supported in \(I_l\) and one four-ball probe quadruple with \(\int q_l\,d\sigma_{\nu,g_l,\mathbf f_l}\ne0\). Otherwise that interval would be inactive. Weak continuity of this reading and (4) bound \(\zeta_{\mathcal R_{R_j}\mu}(I_l)\) below by a positive constant for all large \(j\), simultaneously for every chosen \(l\). Back in original units, there are \(b_l>0\) such that
\[
         \zeta_\mu(I_l/R_j)\ \ge\ b_l\,R_j^{-2} S_\mu(1/R_j).             \tag{5}
\]
In particular the contribution of each window to the *full* susceptibility at frequency \(1/R_j\) is at least a fixed fraction, after division by \(R_j^{-2}+m^2\) in the band. Its activity is tested by the true connected magnetic moment. The [infinite active-mass result](active-mass-tail.md) permits arbitrarily many fixed disjoint windows, with constants and locations depending on the chosen finite family. A non-Gaussian tangent recurrent at large dilations must thus have infinite infrared susceptibility in its active positive masses, even if a continuum of passive masses is present near zero.

If the compact family of all actual tangents contains no Gaussian law, (5) has a uniform version at **every** scale on **every** tangent. At each law choose one positive finite band and a nonzero smooth weighted reading as above. Its nonvanishing with a quantitative margin persists in an open neighborhood by weak continuity. A finite cover gives fixed \(0<u<v<\infty\) and \(b>0\) for which
\[
             \zeta_\mu([u/R,v/R])\ \ge\ b R^{-2}S_\mu(1/R)
                               \quad(0<R<\infty,\ \mu\in\mathcal K).     \tag{6}
\]
One may similarly use any prescribed finite number of simultaneously disjoint windows, with a finite list of window families. Alternatively failure of (6) for every choice of band and constant selects a Gaussian Ward tangent by compactness, by taking the bands \([1/j,j]\) at accuracies \(1/j\). This gives a spectral branch test based on the mass carrying interaction, rather than on the entire magnetic two-point measure.
