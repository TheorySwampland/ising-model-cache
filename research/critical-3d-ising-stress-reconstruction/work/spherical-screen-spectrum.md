# The real mass spectrum of the rotation-averaged screened tensor on radial magnetic pairs

Fix a screening mass \(\mu>0\) and average the **entire** tensor prescription \(T^{(\mu)}\) of [the screened force construction](scalar-region-response.md) over spatial frames by Haar measure on \(SO(3)\), rotating both differential operators and all three scalar channels about the origin. Each summand has the exact symmetric-strain Ward response on smooth three-dimensional magnetic words, hence so does its average. The actual finite-table spin interpolation on the selected interacting branch applies to the averaged mixed target as in the linked paper. The computation here is for an ordinary trace mask \(I\phi\) with \(\phi\ge0\) smooth, nonzero, compact and radial, centered at the origin. The magnetic test is the centered product of nonzero, nonnegative smooth radial volume profiles \(f,g\) supported in a ball and a disjoint concentric shell, translated together by \(\xi\). The magnetic tangent is window-normalized and Euclidean with a nonzero regular Yukawa covariance \(K\); take the actual selected contact-free tangent for the reflected test. The following exterior calculation uses the true force \(g_F=\nabla h_0\) of this pair:
\[
      h_0\in C_c^\infty,\qquad m_0=\int h_0=-\tfrac13\iint f(p)g(q)
                    |p-q|K'(|p-q|)\,dp\,dq>0 .
\]
These facts follow from the [radial force formula](coulomb-vacuum-obstruction.md). Normalizations of the two profiles are held fixed when taking translations.

Outside the compact region of possible overlaps the averaged trace response is exactly
\[
        \overline T_{F+\xi}(I\phi)=\frac1{4\pi r}
                  \int_0^{2\mu} e^{-mr} H(m)\,dm,\qquad r=|\xi| .             \tag{1}
\]
The signed density is strictly negative on this interval except at \(0\) and \(\sqrt 2\mu\). It vanishes quadratically at those two masses. In particular the long-distance reading has a nonzero \(r^{-4}\) leading coefficient proportional to \(m_0\). The original fixed-frame nonreal-energy arcs are absent from (1). A new compatibility test uses the *actual* radial magnetic spectrum and its dependence on the pair.

## Transform of the full tensor

Use Fourier transform \(\int e^{-ik\cdot\xi}d\xi\), write \(z=|k|\), \(d=k/z\) for real nonzero momentum, and fix the original frame with \(n_j=e^{\mu x_j}\). Set
\[
 H_0(z)=\int h_0(y)e^{iz d\cdot y}dy,\quad
 P_j(zd)=\int e^{-iz d\cdot x-\mu x_j} C_\mu(I\phi)(x)\,dx,\quad
 C_\mu(I\phi)=\sum_l e^{\mu x_l}(-\partial_l\phi+2\mu\phi).
\]
Radiality makes \(H_0\) independent of \(d\). Apart from the compactly supported force-only contribution, the transformed trace reading in this frame is
\[
 \frac{H_0(z)}{\mu^2}\sum_j
        \frac{(-izd_j)(zd_j-i\mu)^2 P_j(zd)}
             {z^2-2i\mu z d_j}.                                               \tag{2}
\]
Indeed in the convolution of \(-\mu^{-2}\partial_j^2Y_\mu\) against the translated \(e^{-\mu y_j}\partial_jh_0(y)\), set \(w=x-\xi-y\), with \(y\) in the original magnetic coordinates. The three factors in Fourier space are the compact mask transform \(P_j\), the magnetic integral \(-ik_j H_0\), and the Yukawa transform at \(k-i\mu e_j\) with the two derivatives. One can first damp the kernel tilt by \(e^{(\mu-\epsilon)w_j}\). It tends in tempered distributions to \(e^{\mu w_j}\partial_j^2Y_\mu\), treating its local distributional singularity by multiplication by smooth functions. Away from \(k=0\) the transformed rational functions converge locally smoothly. This calculation gives the actual response, including its tensor coefficients.

The Haar average is the ordinary uniform direction average of (2), since the fixed inputs and mask are radial. Write \(c=d_1\), and \(\bar P(z,c)\) for the azimuthal average of \(P_1(zd)\) at this cosine. The three averaged terms agree by permutation symmetry. The resulting radial transform outside the compact force contribution is
\[
 \frac12\int_{-1}^1 \frac{N(z,c)}{z^2-2i\mu zc}\,dc,\qquad
 N(z,c)=3\mu^{-2}H_0(z)(-izc)(zc-i\mu)^2\bar P(z,c).
\]
Its continuation in \(z\) is even and analytic away from the imaginary segment \([-2i\mu,2i\mu]\). The azimuthal average is smooth up to \(c=\pm1\); for example in the power series of the compact Fourier transform, averaging leaves only even powers of the transverse radius \(\sqrt{1-c^2}\). At \(z=im\), \(0<m<2\mu\), the cut crosses the integration interval at \(c_*=m/(2\mu)\). Approaching from \(\Re z>0\) gives the positive imaginary boundary sign of \(2\mu m(c-c_*)\). The right boundary value minus the left is \(-2\pi i N(im,c_*)/(4\mu m)\), by the elementary Cauchy jump formula. An integral \(\int H(l)(z^2+l^2)^{-1}dl\) has jump \(-2\pi i H(m)/(2m)\). Hence the exact density in (1) is
\[
 H(m)=-\frac{3m^2}{4\mu^4}\left(\mu-\frac{m^2}{2\mu}\right)^2
                   H_0(im)\bar P(im,m/(2\mu)).                              \tag{3}
\]
For the exterior inversion, the radial Fourier inversion integral is the whole-line contour integral of \(z e^{izr}\) times the even radial transform, divided by \(4\pi^2ir\). The compact offset transforms obey bounds \(C_N(1+|z|)^{-N}e^{L|\Im z|}\) by integration by parts, taking \(L\) to cover the summed radii of the magnetic and tensor compacts for their product. For \(|z|>4\mu\) the denominator has size at least \(|z|^2/2\). Thus for \(r>L\) the upper contour reduces to the calculated jump. At the upper endpoint there is at most a logarithm, and near zero the numerator factor \(zc\) cancels the apparent pole (use \(c/(z-2i\mu c)\) and the Cauchy formula); there are no endpoint residues. The real Fourier boundary cannot hide a distribution supported at zero: such a difference is a polynomial in \(\xi\), while the physical convolution tends to zero uniformly as \(|\xi|\to\infty\). Indeed the critical directional exponential tilt costs at most \(C e^{\mu|\xi|}\) and the differentiated Yukawa kernel at separated compact offsets is bounded by \(C e^{-\mu|\xi|}/|\xi|\). The displayed radial transform on real momenta is integrable and its inverse tends to zero as well. The compact force-only term vanishes in the exterior.

For \(z=im\), integration by parts gives
\[
 P_1(im d)=\sum_l((3-\delta_{l1})\mu+md_l)
       \int e^{\mu(x_l-x_1)+m d\cdot x}\phi(x)\,dx .
\]
This is strictly positive at \(d_1=m/(2\mu)\) throughout \([0,2\mu]\). Also \(H_0(im)>0\) for \(m>0\): in \(\int e^{-m d\cdot y}d\cdot\nabla h_0(y)dy=m H_0(im)\) the pair integrand contains \(K'(|p-q|)\,d\cdot(p-q)(e^{-m d\cdot p}-e^{-m d\cdot q})/|p-q|\), nonnegative and positive on an open product set. At zero \(H_0(0)=m_0\). Thus (3) fixes the sign, the double interior zero and the quadratic behavior at zero. Its leading term is \(-3m_0\bar P(0,0)m^2/(4\mu^2)\). Direct Laplace integration gives the claimed exterior power.

## Testing the actual radial magnetic state

Let \(d\rho_F(m)\) denote the scalar mass measure of the centered radial pair, normalized by \(Y_m\) in its exterior autocorrelation. The [reflected radial-pair theorem](coulomb-vacuum-obstruction.md) gives a shell disintegration of the corresponding translated-state Gram measure, with lower edge \(2\inf\operatorname{supp}\eta\) for the magnetic Yukawa measure \(\eta\). A finite vacuum vector for a fixed buffered mask must give a cross spectral measure compatible with this Gram measure. In particular (1) requires \(H(m)dm\ll d\rho_F(m)\). If the magnetic mass edge is positive, the required density near zero contradicts the strict two-particle threshold. More generally, losing the absolutely continuous magnetic-pair spectrum on any subset of positive Lebesgue measure in \((0,2\mu)\) is already fatal. The sharper necessary and sufficient condition for **one fixed pair and its common buffered translations** is
\[
           H(m)dm=b(m)d\rho_F(m),\qquad
                       b\in L^2(d\rho_F)\quad\text{on }[0,2\mu].             \tag{4}
\]
To see this, place the radial tensor and magnetic centers at positive distances \(s_T,s_F\) on opposite sides of the mirror, exceeding their individual radii. In the cyclic translation span of the magnetic pair the Gram measure for the centered state is \(e^{-2s_FE}d\rho_F(m)d^2k/(2E)\) up to the common Fourier constant. Uniqueness of the damped Fourier–Laplace transform in the extra translations fixes the cross measure to have the same shell factor with \(e^{-(s_T+s_F)E}H(m)dm\). The squared norm of the required representing functional is proportional to \(\int |b(m)|^2d\rho_F(m)\int e^{-2s_T E}d^2k/(2E)\), with the inner integral evaluated on the mass \(m\) shell. This positive weight is bounded above and away from zero for \(0\le m\le2\mu\). Conversely the resulting square-integrable multiplier defines the vector on this cyclic span. This tests one magnetic word's translates and its Gram norm; extending the same vector to multiple such words imposes their joint Gram relations.

On the **Coulomb Gaussian branch**, when realized by the actual selector under its growth hypothesis, (4) holds separately for every such nonnegative pair. Its radial autocorrelation at \(r>2L_F\) is exactly \(2c^2(\int f\int g)^2/r^2\) for \(K(r)=c/r\). Wick leaves the two crossed products, and spherical harmonic mean value applies successively to each separated Coulomb leg. Thus \(d\rho_F\) is a positive constant times \(dm\), while (3) is bounded and compactly supported. Nevertheless **one fixed reflected tensor vector cannot give the predicted readings on two equal-integral pairs of different radii**. Use a simultaneous spatial dilation of both profiles, normalized to keep their two integrals fixed, with factor \(d\ne1\). Take a common buffer large enough for all four supports. The same Wick/mean-value calculation for the two autocorrelations and their cross correlation gives zero reflected norm for the difference of the two centered radial states. All of their equally translated exterior readings against a finite vector must be identical. In (3), however, the leading coefficient of the \(r^{-4}\) trace tail scales with \(m_0\), which changes by the factor \(d^{-1}\) since \(-rK'(r)=c/r\). The predicted readings differ. This rules out the orientation-averaged prescription in a fixed reflected norm on this branch, where a different native Gaussian Ward stress already exists. On a gapless interacting tangent the pair spectrum and the Gram relations between pairs must still be checked; neither the Gaussian calculation nor the positive-gap argument asserts their outcome there.
