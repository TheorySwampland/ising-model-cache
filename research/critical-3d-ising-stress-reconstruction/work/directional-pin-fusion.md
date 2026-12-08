# The directional contact and the finite part of two coalescing magnetic pins

Let \(K=\int G_m\,d\eta\) be the regular part of any measured Gaussian magnetic tangent, with \(\int(1+m^2)^{-1}d\eta<\infty\). Fix a midpoint \(c\) and a unit direction \(n\), and let \(p=c+rn/2,\ q=c-rn/2\). Write \(B_r(x)=\int B^m(x;p,q)d\eta\) for the canonical two-source stress kernel of [the differentiated pin theorem](gaussian-magnetic-pin.md). The continuum results below concern this kernel for any positive mass measure under the stated integrability condition. The Gaussian hypothesis gives its original-spin realization. A white covariance component is allowed at every step.

If the regular part is nonzero, the finite signed matrix measures have the limit
\[
       \frac{B_r(x)\,dx}{-r K'(r)}\ \rightharpoonup                  -n\otimes n\,\delta_c \qquad(r\downarrow0).                   \tag{1}
\]
The magnitude of the anisotropic contact is thus read from the measured covariance even when there is no limiting short-distance exponent. For the unnormalized reading on arbitrary smooth masks whose value and first derivatives vanish at \(c\), a finite limit for **every** such mask exists precisely when
\[
                        \int (1+m)^{-1}d\eta(m)<\infty .                         \tag{2}
\]
When (2) fails, one explicit smooth traceless quadratic mask near \(c\) gives divergence to positive infinity. On masks with vanishing derivatives through order two, the unnormalized limit always exists. There is a divergence-free distribution on all smooth masks extending these readings, obtained by one explicit scalar point subtraction in the mass integral.

## Total variation and the directional limit

For one mass put \(s=mr\), rescale distances by \(r\), and write \(l_1,l_2\) for the distances from the rescaled point to the two rescaled poles at unit separation. In the prolate coordinates \(u=l_1+l_2\ge1,\ v=l_1-l_2\in[-1,1]\), the volume element after integrating the azimuth is \(\pi l_1l_2\,du\,dv\). The product of the two gradient magnitudes is therefore bounded in total integral by a constant times
\[
  r^{-1}\int_1^\infty e^{-su}\!
    \int_{-1}^1 \left[\frac1{l_1l_2}
          +s\left(\frac1{l_1}+\frac1{l_2}\right)+s^2\right]dv\,du .
\]
The trace mass term uses just the \(s^2\) summand. The first and second geometric inner integrals are \(4u^{-1}\log[(u+1)/(u-1)]\) and \(4\log[(u+1)/(u-1)]\), respectively. For \(s\ge1\), set \(w=s(u-1)\). The logarithm is at most \(\log(1+2s)+\log(1+1/w)\), whose integral with \(e^{-w}\) is \(O(1+\log(1+s))\). Including the constant last summand bounds the integral by \(C r^{-1}(1+s)e^{-s}\). For \(0\le s\le1\), the two differentiated factors are pointwise bounded by their massless values, whose product is integrable at both poles and infinity. The mass term integrates to \(C s e^{-s}/r\) for \(s>0\) and vanishes for \(s=0\). This proves the absolute estimate used in [the radial pair calculation](squeezed-radial-pair.md) with a uniform constant. Its mass integral is precisely bounded by \(C[-rK'(r)]\).

For \(|x-c|>d\) and \(r<d/2\), write \(R=|x-c|\). The kernel is bounded there by \(C R^{-4}(1+mR)^2 e^{-mR}\) with absolute constants, including the trace mass term. Its total integral in that region is at most \(C_d e^{-md/2}\), uniformly in \(r,n\), including at zero mass. This gives a bounded far tail after mass integration. At fixed \(r>0\) the full tensor mass is exactly \(rK'(r)n\otimes n\). Indeed test its Ward equation with a compact cutoff of the affine velocity \(H(x-c)\) for each symmetric constant \(H\); the strains are uniformly bounded, and the absolute integral just established permits removal of the cutoff. Finally \(-rK'(r)\ge b/r\) for small \(r\), since some bounded mass interval has positive measure. Testing a bounded continuous mask, the near part after freezing the mask costs its modulus of continuity at \(c\) times the uniform normalized total variation, and the far remainder tends to zero. This proves (1), uniformly over direction for masks in compact equicontinuous families.

## The exact condition at the next mask order

Use \(c=0\) for the estimates. For \(j=2,3\), fixed compact mask box, and \(r\le1\), one has
\[
  \int_{\rm box}|x|^j |B^m(x;p,q)|dx\le C_{\rm box}(1+m)^{1-j}.              \tag{3}
\]
For \(m\ge1\) scale \(y=mx,\ t=mr\). The prefactor is \(m^{1-j}\) and the remaining integral has mass one. Inside \(|y|<2t\), both scalar and gradient leg magnitudes are bounded by \(C e^{-l_i/2}/l_i^2\), where now \(l_i=|y\mp tn/2|\). The product bound integrates against \(|y|^j\) to at most \(Ct^{j-1}e^{-t/2}\), using \(l_1+l_2\ge t\) and the scaling of \(\int l_1^{-2}l_2^{-2}dy=C/t\). Outside \(|y|\ge 2t\) the integrand is bounded by \(C|y|^{j-4}e^{-|y|/2}\), integrable for both orders. For \(m\le1\) on the fixed box the same interior and exterior split in the physical coordinate gives a uniform bound, since both pole distances are comparable to \(|x|\) in the exterior. It also shows that at each fixed mass the integral on \(|x|<d\) is \(O_m(d^{j-1})\) whenever \(r<d/2\). Thus a compact mask bounded by \(C|x|^j\) has the coincident-pole ordinary integral as its limit at each mass. Dominated convergence in (3) gives the assertion for \(j=3\) always and for \(j=2\) under (2).

For necessity rotate \(n\) to \(e_3\). Choose a nonnegative smooth compact cutoff \(\chi\) equal to one in a ball about zero and let the only nonzero components of the mask be
\[
             h_{11}=-h_{22}=\chi(x)(x_1^2-x_2^2).
\]
For every mass and every split its contraction with \(B^m\) is **nonnegative pointwise**, namely
\[
 2\chi(x)(x_1^2-x_2^2)^2
    \frac{G'_m(|x-p|)G'_m(|x-q|)}{|x-p|\,|x-q|}.
\]
At coincident poles the integral on that ball, after angular integration, is a positive constant times \(\int_0^{d}e^{-2mR}(1+mR)^2dR\). This is bounded below by \(b_d/m\) at large mass. If (2) fails, Fatou's lemma in \(dx\,d\eta\) forces the original split reading to tend to positive infinity. All constant and first jet contributions vanish in this test. This proves the necessity for each chosen pin direction.

## A divergence-free extension for general spectra

The [fused single-mass potential](fused-yukawa-tensor.md#the-uniquely-extended-tensor-and-its-positive-scalar-potential) is
\[
 U_m(x)=\frac1{16\pi}\int_{2m}^\infty (1+4m^2/t^2)G_t(x-c)dt .
\]
For \(m>0\) its full integral is \(1/(24\pi m)\), by \(\int G_t=t^{-2}\). Its absolute first spatial moment about \(c\) is \(O(m^{-2})\), by \(\int |x|G_t(x)dx=2t^{-3}\). At \(m\le1\), including zero, the local bound \(U_m(x)\le C|x-c|^{-2}\) suffices. Define a scalar distribution by
\[
 U^{\rm ren}=
  \int_{[0,1]} U_m\,d\eta(m)+
  \int_{(1,\infty)}\left(U_m-\frac{\delta_c}{24\pi m}\right)d\eta(m),\qquad
 T^{\rm ren}_{ij}=(\partial_i\partial_j-\delta_{ij}\Delta)U^{\rm ren}.       \tag{4}
\]
Testing the high-mass integrand uses only the Lipschitz bound of the scalar test times \(O(m^{-2})\). Changing the positive mass cutoff changes the extension by a finite multiple of \((\partial_i\partial_j-\delta_{ij}\Delta)\delta_c\). On a mask whose derivatives through order two vanish at \(c\), the subtracted contact in (4) is zero, and the single-mass integration by parts of the linked proof gives the coincident integral. Estimate (3) justifies integrating it in mass. Thus (4) extends exactly the raw limits on those masks and is divergence free. The one scalar contact describes the full ambiguity among rotation- and reflection-covariant symmetric divergence-free extensions of these readings. Indeed a difference factors through the second jet at the point. Its Fourier polynomial about the midpoint has the form \(A\delta_{ij}+B|k|^2\delta_{ij}+Ck_i k_j\) by orthogonal covariance. Taking its divergence forces \(A=0,\ C=-B\). More explicitly let \(P_h\) be the second Taylor polynomial at \(c\) multiplied by any fixed compact smooth cutoff equal to one near \(c\). Then
\[
             B_r(h)-B_r(P_h)+T^{\rm ren}(P_h)\longrightarrow T^{\rm ren}(h).
\]
Here the finite split subtractions depend only on the measured quadratic mask jet. They specify the extension even for a nonintegrable plane covariance.

For the native statements first take the magnetic subsequence at fixed positive \(r\) with separately rounded pins; the [pin theorem](gaussian-magnetic-pin.md) holds on every compact set of distinct positions. Then take \(r\downarrow0\). A common sufficiently slow choice of decreasing physical splits on the original meshes gives the same results on compact midpoint sets, directions and bounded compact smooth-mask families (use the pin gaps at each stage, and \(a/r\to0\)). In the subtracted expression use the same native tensor for the raw mask and its fixed jet tests. These limits assign no value to the square of a spin pinned at a single site.
