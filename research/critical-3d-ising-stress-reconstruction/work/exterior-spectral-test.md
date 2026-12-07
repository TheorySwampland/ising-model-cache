# Which positive smearings of the force dipole can pass a reflected norm test?

Use the [window and actual contact-free selector](../input/foundation.md) and its nonzero radial magnetic covariance \(K\). The earlier [dipole correction](coulomb-vacuum-obstruction.md) cancels the forbidden harmonic tail of the Coulomb tensor for every compact radial pair. Its fixed smooth bump nevertheless gives divergent native reflected norms on another fixed buffered mask. Even adapting the positive smoothing radius to the source separation cannot repair this. The obstruction comes from a compactly supported response which extends beyond the physical magnetic support. There is a different obstruction when the smearing stays on the line segment. These tests concern finite reflected norms in addition to the distributional one-insertion Ward identity.

## Family and conclusions

For ordered distinct labels \(p,q\) put \(d=p-q\), \(a=\nabla K(d)\), \(M_{ij}=d_i a_j\), and \(j=a(\delta_p-\delta_q)\). The matrix \(M\) is nonzero negative semidefinite since the nonzero positive Yukawa measure gives \(K'(r)<0\). Let \(\pi_{p,q}\) be a positive probability measure depending weakly continuously on the unordered pair, translation and rotation covariant. Assume its supports are uniformly bounded on compact sets of separated labels. This includes positive midpoint bumps of any fixed radius, adaptive compact bumps with weakly continuous profiles, probability measures on a path, and endpoint atoms. Define
\[
 P_{ij}=M_{ij}\pi_{p,q},\qquad
 B_{ij}=B^C_{ij}(j+\operatorname{div}P)+P_{ij},\quad
 B^C_{ij}(l)=\partial_iG*l_j+\partial_jG*l_i-\delta_{ij}\partial_kG*l_k,
 \quad G(x)=(4\pi|x|)^{-1}.
\]
The dipole correction preserves \(\partial_i B_{ij}=-j_j\). In these results its two-source readings are tested only on ordinary smooth compact magnetic profiles at positive separation. A native sequence need only converge on the translated probes in the relevant test below and have the stated vacuum centering. It may also initially converge on a linear family dense on the needed buffered source supports: bounded reflected norm and magnetic Gram convergence extend its limiting functional to the reflected span, and continuity of each proposed reading extends the equalities by smooth approximation.

1. A finite buffered **vacuum** norm for every fixed mask realizing this prescription forces \(\operatorname{supp}\pi_{p,q}\subset[p,q]\) for every pair. A positive three-dimensional smoothing therefore fails even if its width depends on \(p,q\).
2. If this segment condition holds but any \(\pi_{p,q}\) charges the open segment, finite buffered norms for every fixed **one-magnetic-spectator** vector \(T(h)X(f)\) are impossible. In particular this applies to uniform line tension. With the assumed symmetries, the only positive prescription surviving both necessary support conditions is \(\pi_{p,q}=(\delta_p+\delta_q)/2\); its further magnetic spectral obstruction is given below. The conditions here do not restrict all possible divergence-free corrections of a Ward tensor.

## A radial exterior integral with definite sign

Suppose an open set of positive \(\pi_{p,q}\)-mass lies strictly outside a ball of radius \(R\) centered at the origin, with both endpoints strictly inside. Such a ball exists after a rigid motion whenever a support point lies outside \([p,q]\): strictly separate it from the segment by a plane and approximate the containing half-space locally by a sufficiently large ball. Small perturbations of the center preserve the strict clearances and make the two endpoint radii distinct and positive. Pick nonnegative radial smooth source profiles \(f,g\) supported in disjoint thin annuli about these radii, positive near the selected endpoints. Weak continuity preserves positive exterior mass on an open product patch. Center the magnetic word by subtracting its expectation.

Use a bar for averaging against \(f(p)g(q)\,dp\,dq\). Covariance makes \(\bar j=\nabla h_0\) radial with \(h_0=0\) outside the physical ball, choosing the compact primitive. The same holds for \(-\operatorname{div}\bar P=\nabla h_d\) distributionally. To use ordinary radial functions, convolve all tensor-position data with a nonnegative radial smooth unit mollifier of sufficiently small radius. Choose the strict clearances above so both smoothed source supports remain inside \(R\) and some smoothed \(\bar P\) has strictly negative trace outside \(R\). Write \(P_r(r),P_t(r)\) for the radial and either tangential eigenvalue of the resulting smoothed average. Both are nonpositive pointwise, by positivity of the averaging and of the mollifier. In this paragraph the smoothed force and its primitive carry the same notation. Radial divergence gives
\[
 h_d(r)=-P_r(r)+2\int_r^\infty (P_r(s)-P_t(s))\,ds/s.
\]
The trace of \(B^C(\nabla h)\) equals \(h\), since \(-\Delta G=\delta_0\). Hence beyond \(R\) the smoothed averaged trace equals \(-h_d+P_r+2P_t\). Integration in the radial measure gives, omitting the common angular factor,
\[
 \int_R^\infty r^2\operatorname{tr}\bar B(r)\,dr
 =\int_R^\infty\left[
 \left(\frac{4r^2}{3}+\frac{2R^3}{3r}\right)P_r(r)
 +\left(\frac{8r^2}{3}-\frac{2R^3}{3r}\right)P_t(r)\right]dr<0.
\]
Both coefficients are strictly positive. The trace therefore has a nonzero reading at some \(r_0>R\), and equals exactly zero past a sufficiently large radius by compact support of the smoothed \(P,h_0,h_d\). For the trace alone compact support follows from radiality; no mass-threshold estimate is necessary. The fixed small radial mollifier times the identity matrix is precisely the tensor mask that realizes this reading at a center \(r_0e\). Its radius can be taken smaller than the original clearance from the magnetic supports to \(R\).

Place a reflection plane in the resulting gap, and fix the tensor mask on its side. Choose the centered magnetic word on the opposite side slightly closer to the plane than the position giving the nonzero reading. Translate that magnetic word farther inward by \(t>0\). Any finite-norm limiting vacuum vector \(U\) for the mask would give \(C(t)=\langle U,e^{-tH}v\rangle\) on these translations, where \(v\) is the opposite-side magnetic vector in reflected coordinates. This function is real analytic for \(t>0\) because \(H\ge0\). Its eventual zero and its measured nonzero value at finite positive \(t\) contradict the identity theorem. The same inference for a native sequence follows from native reflection Schwarz and passage to the magnetic Gram limit along any alleged bounded subsequence. The mirror may be chosen along a lattice axis by arranging the configuration about that axis; site or time rounding converges for each fixed smooth magnetic probe. Even the original fixed-radius choice therefore has a particular mask on which the reflected norm tends to infinity if these readings hold.

## A test with one spectator on the tensor side

Now let the entire family be segment-supported and fix a pair with positive smearing mass in its open segment. Applying \(\Delta\) to the trace before smearing gives the exact distributional identity
\[
 \Delta\operatorname{tr}B=\operatorname{div}j+
       \partial_i\partial_j P_{ij}+\Delta\operatorname{tr}P .
\]
For distinct fixed endpoints, on their open complement the right side equals
\( |d|K'(|d|)(\partial_{\hat d}^2+\Delta)\pi_{p,q}\).
Choose coordinates along the segment, a nonnegative one-dimensional \(\chi\) with support strictly inside it and positive smearing integral, and a smooth transverse compact bump \(\omega\) with \(\omega(0)=0\) and \(\Delta_\perp\omega(0)>0\). With \(h(x)=\chi(x_\parallel)\omega(x_\perp)\) all longitudinal terms integrate to zero at this pair, and the trace mask \(I\Delta h\) reads a strictly negative value. Shrinking ordinary nonnegative magnetic bumps around the endpoints preserves the sign by weak continuity. The tensor mask has positive longitudinal distance from both magnetic balls. Take the segment direction to be lattice time, the fixed magnetic bump \(f\) on the near side with the tensor mask, and the remote bump \(g\) beyond a mirror separated from both by positive gaps.

Keep the times fixed and translate \(g\) by a transverse vector \(z\). For all sufficiently large \(|z|\), all joining segments miss the support of \(h\). Indeed the fraction along any segment at a time in its support is bounded below by a positive constant measured from the fixed magnetic ball. The longitudinal gaps also ensure that neither endpoint meets the mask. Thus the translated trace-Laplacian reading vanishes on a spatial open set and is nonzero near \(z=0\). If the fixed reflected norms of the native vectors \(T(I\Delta h)X(f)\) were bounded along any subsequence, magnetic Gram convergence would give a finite vector \(U_f\) on the closed span of opposite-side one-magnetic preparations. With a fixed positive time gap \(s\) left free this reading would be
\[
 z\longmapsto \langle U_f,e^{-sH+i z\cdot P}v_g\rangle .
\]
The [magnetic OS forward cone](angular-spectrum.md) makes this function holomorphic for \(|\operatorname{Im}z|<s\), so the indicated zeros are impossible. Equivalently, one can build the bounded functional on all the translated preparations with a strictly smaller buffer and keep the excess gap \(s\) in the semigroup. These are still the original smoothed two-magnetic measurements. No identification of a three-field pointwise analytic stress kernel is required. This separates the norm that detects the uniform central segment from the vacuum norm that detects a positive transverse spreading. Finally, rotation by a half turn exchanging the endpoints, combined with exchange symmetry of the kernel, fixes the two remaining endpoint weights at one half.

## The remaining two atoms differentiate the magnetic mass measure

Even the endpoint prescription has a restrictive one-spectator test. Let \(\nu\) be the magnetic Yukawa measure in the squared mass \(\lambda=m^2\), extended by zero to the negative real axis. If all the above one-spectator norms for the endpoint prescription are finite, then locally on the **whole** real axis
\[
 d\nu=F(\lambda)\,d\lambda,\qquad \sqrt F\in H^1_{\rm loc}(\mathbb R).
 \tag{1}
\]
In particular no atom or singular spectral component is allowed. The magnetic covariance would be integrable at large three-dimensional distance. These conditions already fail on an actual recurrent magnetic tangent described below.

Choose \(p\) in a small ball on the fixed tensor side and \(q\) remote in the time direction \(e_0\), so that its entire spatial translate stays outside the fixed tensor mask. Take the compact scalar \(h\) equal to a quadratic polynomial near the entire first ball, with Hessian \(A\) solving \(A+I\operatorname{tr}A=e_0\otimes e_0\); specifically \(A=e_0\otimes e_0-I/4\). In the trace-Laplacian reading only the \(p\) endpoint now meets \(h\), giving exactly
\[
 -\nabla h(p)\cdot\nabla_p K(p-q)
     +\tfrac12(p_0-q_0)\,\partial_{p_0}K(p-q).
 \tag{2}
\]
Use nonnegative product bumps \(f(p),g(q)\) in fixed separated time intervals, each with a smooth nonnegative even spatial bump centered at transverse zero. Translate \(g\) by additional time \(t>0\) and space \(z\). Choose the reflection plane so all these readings have a fixed positive buffer. A bounded native reflected norm for \(T(I\Delta h)X(f)\) would realize (2) against these translations by a finite magnetic OS vector.

Here are the spectral details of this inference. Up to the one constant in the definition of the Yukawa measure, the spatial Fourier kernel at positive time \(u\) is the integral of \(e^{-uE}/(2E)\) against \(d\nu(\lambda)\), where \(E=\sqrt{|k|^2+\lambda}\). For a remote magnetic bump \(g\) its buffered translated magnetic vector has spectral measure equal to the pushforward of \(|G_g(E,k)|^2\,d\nu(\lambda)d^2k/(2E)\). The function \(G_g\) is the Fourier transform in space and Laplace transform in the time offset of the bump, with the buffer included; this follows directly from the reflected two-point Gram matrix. By spectral Schwarz, the cross measure between any finite vector and the reference magnetic vector \(v_g\) has an \(L^2\) density relative to the spectral measure of \(v_g\). On compact sets where \(E>0\) it thus has an \(L^2_{\rm loc}\) density relative to the pushforward of \(d\nu\,d^2k\). This uses the locally bounded factor \(|G_g|^2/(2E)\), with no assumption on the rest of the magnetic Hilbert space.

Insert the same spatial Fourier kernel in (2) before the two smearings. The answer is a Laplace–Fourier transform with integrand
\[
 e^{-tE+i k\cdot z}\,[A_0(E,k)+t B_0(E,k)]\,d\nu(\lambda)d^2k .
\]
Here \(A_0\) is smooth and locally bounded for \(E>0\). The factor \(t\) comes only from \(p_0-q_0-t\). Its coefficient \(B_0\) equals \(-1/4\) times the product of the two spatial Fourier transforms and the two temporal Laplace transforms (with opposite time signs and the fixed gap absorbed), up to the common nonzero normalization. Indeed \(\partial_{p_0}\) multiplies \(e^{-(q_0+t-p_0)E}\) by \(+E\), cancelling the original \(1/E\). The two time transforms are strictly positive for real \(E\), and both spatial transforms are positive in some small disk about \(k=0\). Hence on a closed annulus inside that disk, bounded away from zero, \(B_0\) is smooth and nonvanishing on every compact energy interval. All Fourier signs can be reversed together.

In variables \((E,k)\) let \(\mu\) be the pushforward of \(d\nu d^2k\). Uniqueness of the Laplace–Fourier transform identifies the distribution \(A_0\mu+\partial_E(B_0\mu)\) with the finite-vector cross measure there: multiplication by \(t\) in the transform is differentiation of the spectral distribution. For uniqueness, damp by a large positive time to handle the compact magnetic offsets, analytically continue the remaining time, and use Fourier uniqueness for tempered distributions. The polynomial growth after damping follows also directly from the locally finite magnetic Laplace measure and the positive buffers. Thus \(\partial_E(B_0\mu)\) has locally an \(L^2(\mu)\) density. In the smooth coordinates \((\lambda=E^2-|k|^2,k)\) this says \(\partial_\lambda(2E B_0\,d\nu d^2k)\) has locally an \(L^2(d\nu d^2k)\) density. The formula follows by applying \(-\partial_E\) to the test function; it remains valid through \(\lambda=0\), since \(k\) is on the annulus. The nonvanishing smooth factor may now be divided out. Integrating against a compact unit \(k\)-bump in that annulus shows \(\nu'=b\nu\) distributionally with \(b\in L^2_{\rm loc}(\nu)\), including at zero. One may shrink the negative-mass-squared neighborhood at zero so \(E>0\).

For completeness, a positive measure whose distributional derivative is locally a finite measure has a locally bounded-variation density: take a primitive of the derivative measure on an interval and the remaining distribution is constant. With \(d\nu=F\,d\lambda\), the identity \(F'=bF\) makes \(F\) locally absolutely continuous. Regularize the square root by \(\sqrt{F+\epsilon}\); its integrated squared derivative is at most \(\int |b|^2F/4\) on each compact interval. Passage to the limit proves (1). Since \(F=0\) at and below zero in its continuous version, one-dimensional Schwarz gives \(F(\lambda)\le\lambda\int_0^\lambda |(\sqrt F)'|^2=o(\lambda)\). Consequently
\[
 \nu([0,\delta])=o(\delta^2),\qquad
 K(r)=\frac{\mathrm{const}}{r}\int e^{-rm}\,d\eta(m)=o(r^{-5}).
\]
For the last estimate integrate by parts using \(\eta([0,m])=o(m^4)\); beyond a small fixed mass use the damped magnetic Laplace integral. A positive gap is allowed by this implication but would also give integrable spatial susceptibility.

The [dyadic recurrent tangent theorem](transverse-scale-frequency.md) gives an actual window-normalized critical Ising subsequence with cube susceptibility \(M(R)=R^{p+o(1)}\) as \(R\to\infty\), \(p\ge3/2\), and the same logarithmic exponent at the short-distance end. It is contact-free, with Coulomb covariance when \(p=2\); for \(p<2\) its short-distance estimate is \(K(r)\le C_\epsilon r^{p-3-\epsilon}\). Those are its own selector conditions and need not coincide with the earlier sharp \(r^{-3/2}\) selector. The present buffered tests require only the nonzero radial contact-free covariance, Euclidean magnetic hierarchy, magnetic Gram convergence and OS cone, all available on this recurrent tangent. Its ordinary three-dimensional susceptibility diverges, contradicting (1). **On this one genuine subsequence, every member of the positive covariant force-dipole smearing family fails a fixed reflected vacuum or one-magnetic-spectator norm test.** The same exclusion holds separately on any other such tangent with infinite three-dimensional susceptibility or failing (1). It leaves signed or more general tensor corrections, and weaker notions of single-insertion convergence, available.
