# Three distant magnetic probes determine a local conditional-force tensor

On any actual magnetic tangent with nonzero regular covariance, three ordinary positive magnetic probes placed outside a given laboratory determine the entire magnetic hierarchy of every shrinking linear prescription built from the original one-site translation forces. The remaining magnetic profile in each of the three measurements varies freely in the laboratory. No bound on the native mask coefficients is needed. In this class, a tensor covariant under lattice translations and admitting mixed distribution limits on all smooth masks cannot obey the Ward identity for even one nonzero compact smooth velocity against all two-source tests. The positive results for position-dependent prescriptions and for velocity subclasses without unrestricted mask bounds have different hypotheses.

## Recovering the velocity distribution

Write \(Y_{p,\nu}=\sigma_{p+e_\nu}-\sigma_{p-e_\nu}\) and \(s_p=(\sigma_p-m_p)/(1-m_p^2)\), with \(m_p\) the ordinary conditional spin mean. Use the positive [one-site force](weighted-volume-ward.md)
\[
    G_a(w)=\sum_{p,\nu} w_\nu(ap)Y_{p,\nu}s_p/(2a).
\]
Consider a centered symmetric prescription \(T_a(h)=G_a(D_a h)\). Here the mask-to-velocity map is a finite linear stencil at each site, possibly position-dependent with unbounded coefficients, and has physical propagation radius tending to zero. For compact masks put \(W_a(h)=a^3\sum_p(D_a h)(ap)\delta_{ap}\). Each stencil is a continuous linear test operator at its fixed mesh. All limits below are along the original magnetic subsequence.

In a fixed ball containing the compact laboratory and a collar, choose three smooth nonnegative nonzero magnetic functions \(g_s\) supported in small distant balls in three independent coordinate directions from the laboratory. In the laboratory the three row vectors
\[
                      M_{s\nu}(x)=\partial_\nu(K*g_s)(x)
\]
form an invertible matrix. Indeed \(K'(r)<0\) for every \(r>0\) by the positive nonzero Yukawa mixture. Each gradient is an average of vectors of strictly positive magnitude in an arbitrarily narrow cone about its own axis by taking the three centers sufficiently far away. The unit directions then have determinant bounded away from zero and the individual lengths are strictly positive on the entire compact. No white term enters these separated probes.

The grid matrices \(M_a\) have smooth extensions converging to \(M\) with all fixed derivatives there. For row \(s\), use the centered difference in each coordinate of
\[
       m_{a,s}(x)=(b(a)/a^3)\,\mathbb E[\sigma_0 X_a(g_s(\cdot+x))].
\]
The [smooth pinned-moment estimate](time-analytic-force.md#local-force-before-taking-a-primitive) gives convergence in every local smooth seminorm. The one-site conditioning identity is exact for a variable magnetic smear \(f\) supported in the laboratory:
\[
 \mathbb E[T_a(h)X_a(f)X_a(g_s)]
                 =\langle W_a(h), f (M_a)_{s\cdot}\rangle .              \tag{1}
\]
For sufficiently fine meshes the remote probe is independent of the *marked spin as a function of spin coordinates*, since its support misses every possible mark; the two magnetic variables retain their original statistical dependence. The surviving differentiated magnetic slot supplies \(b(a) f(ap)\). Translating the neighboring spin back to the origin gives the two stated shifted-profile readings.

Suppose (1) converges for every compact smooth pair \(h,f\) in such laboratories. It is enough to use three probes per compact exhaustion ball. Then \(W_a(h)\) converges as a distribution for every mask, and the limit \(W(h)\) is a continuous linear map from compact test masks to vector distributions. To see the uniformity, on fixed support boxes pointwise boundedness of the bilinear readings in \(h,f\) gives a common bound by finite smooth seminorms. Explicitly for each \(h\) use uniform boundedness in \(f\); the closed sets of \(h\) giving a common estimate \(m\|f\|_{C^m}\) cover the mask Fréchet space. Baire and subtraction yield the claimed bilinear bound. For a vector test \(u\) supported in the larger laboratory, solve \((M_a)^T f_a=u\). Its three scalar components converge smoothly on compacts to those of \((M^T)^{-1}u\), with the same support. Substituting them into (1) proves convergence to a continuous bilinear pairing in \(h,u\). One can multiply \(u\) first by a cutoff equal to one on the possible marks. The limit therefore has support contained in \(\operatorname{supp}h\), and the construction is consistent on overlapping laboratories by uniqueness.

## The higher magnetic orders follow

For a fixed word \(F_a=\prod_i X_a(f_i)\) there is the exact identity \(\mathbb E[T_a(h)F_a]=\langle W_a(h),\Gamma_{a,F}\rangle\), where \(\Gamma_{a,F}\) has a smooth extension in the mark coordinate. In component \(\nu\) it is the sum over nonempty hit sets \(I\) of
\[
 \frac{(-2)^{|I|-1} b(a)^{|I|}}{2a^4}
 \left(\prod_{i\in I}f_i(x)\right)
 \mathbb E\!\left[Y_{0,\nu}\sigma_0^{|I|-1}
            \prod_{j\notin I}X_a(f_j(\cdot+x))\right].
\]
This is the exact spin flip difference of the product at one site, followed by a common lattice translation at every grid value of \(x\). The singleton terms converge locally in every \(C^k\) to \((G_F)_\nu=\sum_i f_i\partial_\nu m_i\) by the same pinned estimate. For more than one hit the prefactor is \(O(b(a)^2/a^4)=o(1)\) by the [original susceptibility and normalization bounds](weighted-volume-ward.md). Every fixed derivative of the other factors stays bounded on compacts by the unchanged magnetic moment bounds, since it falls only on smooth profiles and all the displayed bare spins are bounded. Thus \(\Gamma_{a,F}\to G_F\) in every fixed local smooth norm. Distributional boundedness of the recovered \(W_a(h)\) proves
\[
                  \lim_a\mathbb E[T_a(h)F_a]=\langle W(h),G_F\rangle .
\]
This includes source overlaps and every contact of the original magnetic tangent. At any fixed magnetic order the estimates give joint mixed distributions by the bilinear bounds and the common smooth seminorm bounds for the magnetic profiles. In particular, if the three tests in (1) agree with the Ward response to a specified velocity \(v\) on \(h=e(v)\), then \(W(e(v))=v\) and the same candidate gives the true Ward response to \(v\) at every fixed magnetic order. Here \(v\) and its strain can be enclosed in the same laboratory. For this last, single-velocity implication, distributional boundedness of (1) in \(f\) at that strain alone suffices.

## Rigidity under translations

Assume now that the stencil commutes with lattice translations. The recovered map \(W\) commutes with all continuum translations: approximate a given shift by lattice shifts and use the preceding equicontinuity on compact test families. Its joint distribution kernel is supported on the diagonal by shrinking propagation. In the coordinates of the output point and the input-output difference, simultaneous translation invariance makes it Lebesgue measure in the former coordinate times a distribution in the latter. For example the distributional derivatives in every former coordinate vanish, characterizing constants in those coordinates. The latter distribution is supported at zero and hence a finite sum of derivatives of the delta function. Thus \(W(h)=D(\partial)h\) for a finite-order constant-coefficient matrix differential operator.

If this tensor gave the correct two-source variation for a nonzero compact \(v\) and all the three-probe tests, then \(D(\partial)e(v)=v\). In Fourier variables \(I-D(ik)e(ik)\) equals the identity at zero momentum and stays invertible on an open neighborhood, because the symmetric-gradient symbol is linear and vanishes at zero. Consequently \(\widehat v\) vanishes in that neighborhood. Compact support makes it entire, which forces \(v=0\). This proves the assertion on actual magnetic tests. In particular, for a translation-covariant force-only sequence exact on any nonzero compact displacement at all two-source tests, some smooth local mask and a pair with one of the three fixed distant probes must fail the finite-limit test (1) on an exhaustion laboratory. A separate exterior channel is necessary for a translation-covariant local stress with mixed distributions on unrestricted masks.

## A single compact calibration requires transport across a distant shell

There is an exterior consequence for an arbitrary translation-covariant candidate with two-source mixed distributions. Assume its Ward reading is correct on one fixed nonzero compact smooth velocity \(u\) for every pair of ordinary compact smooth magnetic probes. Choose the least total degree \(m\) with a nonzero vector moment of \(u\). Such a degree exists by analyticity of its Fourier transform. There is a scalar monomial \(P\) of degree \(m\) such that \(P*u=a\ne0\) is a constant vector on all of space: expanding \(P(x-z)\) leaves only the vector moment of degree \(m\). Translation covariance gives the same calibration for every translate of \(u\), by co-translating the magnetic probes. Integrating these exact limiting identities against any compact smooth scalar weight \(w\) gives the true Ward reading on \(w*u\); continuity of the mixed distributions suffices for this integration.

Choose the first positive magnetic bump near zero, the second near \(R a/|a|\), with both shapes and radii fixed. Let \(u\) be supported in a ball of radius \(d\) about the origin after a translation. Take \(w=P\chi_R\), where \(\chi_R=1\) inside the sphere of radius \(R/2-1\) and vanishes outside radius \(R/2+1\). Then \(w*u=a\) inside radius \(R/2-1-d\), and it is zero outside radius \(R/2+1+d\). For all large \(R\) the strain is confined to this shell, at distance at least \(R/2-O(1+d)\) from **both** sources. Its measured two-source tensor reading is exactly the relative translation derivative
\[
                  \iint f(y)g(z)\,a\cdot\nabla_y K(|y-z|)\,dy\,dz .
\]
This has a strict sign. Its absolute value is at least \(\tfrac12 |a|\|f\|_1\|g\|_1\inf_{|r-R|\le C}|K'(r)|>0\) for all sufficiently large \(R\), with \(C\) determined by the support radii. This bound refers to the stated shell mask, including its actual amplitude. The same synthesis works across any smooth closed surface with room on both sides for the fixed displacement support and the transition collar. Cubic covariance permits three independent directions by rotating \(a\). In particular even a single nonzero compact calibration requires exterior mixed data at arbitrarily large fractions approaching one half of the magnetic pair separation. A uniform finite screening distance around the two magnetic sites is incompatible with this calibration.
