# Detecting the translation primary from four separated magnets

Assume an actual contact-free magnetic tangent admits the unitary conformal radial quantization of the [radial primary argument](radial-translation-primary.md), with a real scalar magnetic primary \(\Phi\) and \(K(x)=A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\). Include the spatial reflections of the magnetic law. The following criterion tests for a **coupled dimension-three spin-two primary**, using only ordinary magnetic four-point functions. No candidate stress functional is an input. Under the simple odd scalar and \(1/2<\Delta<1\) hypotheses of [the native lifting theorem](buffered-point-stress.md), a positive test therefore gives an original-spin stress with the uncut Ward identity at every magnetic order. A vanishing test excludes a coupled conformal primary of this kind.

## An angular test with no scalar descendants

Use the unit observation sphere about zero. Fix \(a=e_3,\ n=e_1\) and \(M=\operatorname{sym}[(a\times n)\otimes n]\), with the symmetric part taken with factor \(1/2\). For \(0<r\le r_0<1/4\), put
\[
 Q_r(R)=\Phi(rR(a+n))\Phi(rR(a-n)),\qquad
 Q_r^-(R)=Q_r(R)-\Phi(-rR(a+n))\Phi(-rR(a-n)),
\]
\[
       v_r=r^{2\Delta-4}\int_{SO(3)}
                   (M:RMR^{\mathsf T})\,Q_r^-(R)\,dR.                  \tag{1}
\]
Use Haar probability. The two labels within each reading have strictly positive separation. Reflection relates its radial inner products to the ordinary magnetic law at four distinct labels, two outside and two inside the sphere. Smooth endpoint approximations and finite rotational quadratures give the same readings on the original subsequence. For the actual lattice one can take volume smears until after the magnetic limit at each fixed scale. All fixed-geometry reflected norms are finite by the magnetic pairing bound and the clearances.

The state (1) has spin two and odd parity under \(x\mapsto-x\). Rotational Schur orthogonality gives the first statement, the subtraction gives the second. Only natural-parity even-spin primaries couple to the identical scalar pair: the scalar–scalar–spin structure at a primary is its symmetric traceless polarization evaluated on the single separation direction. At centered antipodes exchange removes odd spin. A scalar family has no odd-parity spin-two descendant at *any* level: commuting translations at level \(k\) give symmetric powers of the vector, whose spins are \(k,k-2,\ldots\) and whose parity is \((-1)^k\). From a spin-two primary of dimension \(\delta\ge3\) the first possible odd-parity contribution has dimension \(\delta+1\). Higher even spins start at dimension at least five. Consequently \(v_{r_0}\) has radial spectrum \(D\ge4\); its atom at four can come only from level one of a coupled spin-two primary at three. This argument allows continuous spectra and arbitrary scalar multiplicities.

Conversely that level gives a nonzero coefficient whenever the primary couples. In the centered antipodal product the leading primary coefficient has polarization \(n_i n_j-\delta_{ij}/3\); no odd level occurs there in its even-parity family. Shifting both points by \(r a\) adds \(rP_a\) applied to this leading coefficient at level one. The odd difference doubles it. In vector times spin two, the equivariant map to spin two contracts one index of each factor with the alternating tensor and symmetrizes the two remaining indices. On these polarizations its value is a nonzero multiple of \(M\). This spin-two component survives the rotation average in (1): its inner product in the \(M\) polarization is proportional to the nonzero integral \(\int (M:RMR^{\mathsf T})^2dR\). It survives unitarity shortening as well. On the level-one total-spin \(j\) component of a spin-two primary at dimension \(\delta\), \([K_i,P_j]\) gives the Gram factor \(2[\delta+(j(j+1)-6-2)/2]\) in the orthogonal tensor-product normalization. At \(\delta=3\) the \(j=2\) factor is \(4\); the null component is \(j=1\). Equivalently conservation kills the divergence, leaving this curl component nonzero. These coefficients act fiberwise in a primary decomposition; a nonzero vector of couplings gives positive norm after projection.

## A dyadic reading and finite-scale bounds

Set \(v=v_{r_0}\), \(X=2^{-(D-4)}\) on its spectral subspace, and use a radial inner product at the unit sphere. For each integer \(k\ge0\) measure
\[
       m_k=\langle v_{r_0},v_{2^{-k}r_0}\rangle_{\rm rad}
          =\langle v,X^k v\rangle=\int_{[0,1]} x^k\,d\mu_v(x).
\]
The relation follows from the factor \(r^{2\Delta-4}\) and magnetic dilation covariance. It proves positivity and monotonicity despite the signed angular weights of the individual four-point tests. The limit \(p=\lim_k m_k=\mu_v(\{1\})\) exists. By (1), \(p>0\) if and only if a dimension-three spin-two primary couples to \(\Phi\Phi\). For example a continuum accumulating at dimension three with no atom gives \(p=0\) even if \(m_{k+1}/m_k\to1\). For \(m_1>0\), an equivalent lower-bound test is
\[
             \sum_{j\ge0}\left(1-\frac{m_{2^{j+1}}}{m_{2^j}}\right)<\infty ,
\]
by the elementary infinite-product criterion; any zero in the tail gives the zero-atom case. This is a criterion for the actual four-point data, not a derived positive Ising lower bound.

There is also an optimal decreasing polynomial upper bound directly from finitely many scales. With \(H_N=(m_{i+j})_{0\le i,j\le N}\),
\[
 U_N=\min_{\sum_{i=0}^N b_i=1}b^{\mathsf T}H_N b,\qquad
                p\le U_N\le m_{2N},\qquad U_N\downarrow p .
\]
Indeed any trial polynomial is one at the endpoint and has squared spectral norm at least \(p\). The trial \(x^N\) gives the upper bound, and the feasible polynomial spaces increase. A finite null relation can also certify an atom. If \(b^{\mathsf T}(m_{i+j}-m_{i+j+1})_{ij}b=0\) while \(b^{\mathsf T}H_N b>0\), the polynomial times \(v\) is supported entirely at \(x=1\); then \(p=b^{\mathsf T}H_N b/|\sum b_i|^2>0\). This finite certificate is necessary as well when the measured spectral support is finite and contains one. These exact zero tests concern limiting moment matrices.

## Norm of the normalized primary from the even quadrupole

An alternative four-spin test gives the normalization as well. Take the unnormalized, scalar-subtracted quadrupole \(V_r\) of [the quadratic construction](scalar-subtracted-quadrupole.md) with its spherical probability convention, smear as there, and contract against a symmetric traceless \(L\) with \(L:L=1\). Write \(w=V_{r_0}(L)\) in the unit sphere. The subtraction places its radial support in \(D\ge3\), without any prior knowledge of a stress. Thus \(p_0=\lim_k\langle w,V_{2^{-k}r_0}(L)\rangle=\|\mathbf1_{\{3\}}(D)w\|^2\) is positive exactly when \(p>0\). At a positive atom let \(J\) be the conserved primary in the coupled direction with the unit-translation coefficient \(\lambda=-3\Delta A/(8\pi)\). Its radial state in polarization \(L\) satisfies
\[
  J(L)=\frac{b_\Delta\lambda}{p_0}\,\mathbf1_{\{3\}}(D)w,\qquad
  \|J(L)\|^2=\frac{b_\Delta^2\lambda^2}{p_0},\qquad
               b_\Delta=2^{3-2\Delta}\,\frac{2}{15}.
\]
To verify the factor, pair \(J\) at radial infinity with the two magnetizations at \(rn,-rn\). The scalar–scalar–primary structure gives \(\lambda (2r)^{3-2\Delta}(n_i n_j-\delta_{ij}/3)\) in radial polarization. The weight \(r^{2\Delta-3}\) and \(\int (n^{\mathsf T}L n)^2d\omega=2/15\) give \(b_\Delta\lambda\). The Hessian subtraction and the center smoothing leave the primary projection unchanged. Uniqueness of the coupled multiplicity direction follows since the scalar–scalar–primary structure is unique and hence the projection of every centered two-magnet state along primary multiplicities is proportional to the same vector. Adding an orthogonal uncoupled conserved primary increases the squared norm for a given two-magnet charge. The formula measures the minimum in this primary sector; no uniqueness of the full theory's stress is required.

For the polarization \(M\) in (1) the separated axial experiment also fixes the absolute normalization: \(p=3p_0\). Write the antipodal pair's leading primary-state coefficient as \(c\,N(n)\), where \(N(n)=nn^{\mathsf T}-I/3\) in the isometric polarization convention, and sum \(\|c\|^2\) over multiplicities. Thus \(p_0=(2/15)^2\|c\|^2\). On the tensor product of a vector with a spin-two tensor let \(C(u\otimes T)=L_u T/2\), where \(L_u\) generates rotations about \(u\). The Casimir gives \(CC^*=(6/4)I\), so \(C/\sqrt{3/2}\) identifies the spin-two summand isometrically. Here \(C(a\otimes N(n))=M\) and \(|M|^2=1/2\). The Haar integral with weight \(M:RMR^{\mathsf T}\) sends the rotated \(RMR^{\mathsf T}\) to \((|M|^2/5)M\). Including the factor two from odd subtraction and the level-one Gram factor four gives \(p=2^2\cdot4\cdot(2/3)|M|^6\|c\|^2/25=4\|c\|^2/75\), as asserted.

With a positive atom the normalized \(J\) already has the separated two-magnet translation charge by the computed coefficient. The principal-value and contact construction and its original-spin lift in the linked proofs start from that primary and normalization. Thus the explicit four-spin criterion can replace the bounded spherical Ward-functional hypothesis for the conditional single-insertion existence theorem. Existence of the conformal magnetic tangent and the sign of its endpoint weight remain inputs to be established in the critical lattice model.
