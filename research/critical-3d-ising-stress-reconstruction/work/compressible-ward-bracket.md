# Two fixed compressible strain probes recover every compact transport

Fix the anisotropic Gaussian density \(\Omega=\rho\,dx\), \(\rho=e^{-x^TAx}\), with positive distinct diagonal entries of \(A\). Write \(L_\rho v=\rho^{-1}\operatorname{div}(\rho v)\), \(e(v)=\operatorname{sym}\nabla v\), \(Z=x_1\partial_2-x_2\partial_1\), and \(Q=Z+x_2=e^{x_1}Ze^{-x_1}\). There is one fixed-range symmetric original-spin tensor whose ordinary strain insertion gives the unit Ward response on
\[
   \mathcal U=\{v\in C_c^\infty(\mathbb R^3;\mathbb R^3): QL_\rho v=0\}.
\]
Its ordered local contact products recover the Ward derivative for **every** compact velocity from one insertion and two antisymmetrized pairs. On each preassigned bounded laboratory the two compressible members of these pairs are fixed once for all velocities and sources. The input magnetic profiles may be arbitrary compact smooth functions, with overlap.

## A tensor allowing a free compressible profile

The equation \(Qb=0\) says precisely that \(e^{-x_1}b\) is invariant under rotations about the third axis. Every such compact smooth \(b\) of zero \(\Omega\)-mean occurs as \(L_\rho v\). Indeed for any smooth compact zero-integral \(g=\rho b\), take compact unit-integral bumps \(\eta_1,\eta_2\) on the line and write \(g_1=\int g\,dx_1\), \(g_2=\int g_1\,dx_2\). The primitives in the indicated coordinates of
\[
  g-\eta_1g_1,\qquad \eta_1(g_1-\eta_2g_2),\qquad \eta_1\eta_2g_2
\]
are compact and form the components of a vector with divergence \(g\). Divide by \(\rho\).

Put \(n=\nabla\log\rho=-2Ax\). On Euclidean rigid fields \(R=a+Sx\), \(S^T=-S\), the polynomial \(p_R=n\cdot R\) determines \(R\). Its linear part determines \(a\), and its mixed quadratic coefficients determine the three entries of \(S\) since the eigenvalues of \(A\) are distinct. For every nonzero polynomial \(p\) the leading term of \(Qp\) is \(x_2p_{\rm top}\). Thus \(R\mapsto Qp_R\) is injective into the cubics. Choose a fixed linear left inverse \(H\) on that polynomial space.

At \(x\) let \(J_x^m\) denote the Taylor polynomial in \(y\) and set \(R_x(y)=v(x)+(\operatorname{skew}\nabla v(x))(y-x)\), with the derivative matrix acting on column vectors. The polynomial \(W_{x,h}=J_x^4(v-R_x)\) is determined by \(h=e(v)\) and its derivatives through order three. Its constant term is zero, its linear term is \(h(x)(y-x)\), and all higher coefficients follow by differentiating \(\partial_i\partial_jv_k=\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}\). Symmetrizing the Taylor coefficients gives a definition for any symmetric mask. The following polynomial-coefficient mask and scalar operators give an identity for every velocity:
\[
 \begin{split}
 B b(x)&=H(J_x^3 b)(x),\\
 D h(x)&=-H\big(J_x^3 Q(\operatorname{tr}h+n\cdot W_{x,h})\big)(x),\\
 v&=D e(v)+B QL_\rho v .
 \end{split}
\]
Indeed the difference of the two cubics passed to \(H\) is exactly \(Qp_{R_x}\). Here \(D\) has order at most four. Form the native tensor by transposing a fixed consistent finite-difference discretization of \(D\) onto the original one-site force scores in [the weighted-volume construction](weighted-volume-ward.md). On every magnetic tangent it measures \(\mathbb E[\delta_{Dh} F]\), with \(\delta_v X(f)=X(-\operatorname{div}(vf))\). This gives the advertised single insertion on \(\mathcal U\). In the [ordered contact construction](ordered-ward-contact.md) substitute \(w_j=D_a h_j\) at its final transpose. Its proof uses just fixed-range masks converging smoothly through each fixed derivative order. It therefore realizes \(\mathbb E[\delta_{u_1}\cdots\delta_{u_k}F]\) for all \(u_j\in\mathcal U\), with the same joint distribution and one-sided reflected-norm statements on these tests.

## Two tilts suffice inside every laboratory

On a neighborhood of a given bounded laboratory choose \(b_1=e^{x_1}\), \(b_2=x_3e^{x_1}\). Extend them to compact smooth functions in \(\ker Q\) by using a rotation-invariant cutoff equal to one on that neighborhood, then subtract an appropriate multiple of \(e^{x_1}\) times a nonnegative rotation-invariant bump in a disjoint exterior region to give each zero \(\Omega\)-mean. Choose compact \(U_j\) by the preceding divergence construction with \(L_\rho U_j=b_j\). For velocities supported in the laboratory the following exact decomposition holds:
\[
    v=v_0+[w_1,U_1]+[w_2,U_2],\qquad
       L_\rho v_0=L_\rho w_1=L_\rho w_2=0 .
\]
Indeed \(db_1,db_2,dx_2\) form a coframe near the laboratory. Write \(\iota_v\Omega= db_1\wedge\alpha_1+db_2\wedge\alpha_2\) by expanding in that coframe. The one-forms are linear in \(v\) and vanish off its support. Define \(\iota_{w_j}\Omega=-d\alpha_j\). Then
\[
  (L_\rho[w_j,U_j])\Omega=w_j(b_j)\Omega
                =-db_j\wedge d\alpha_j .
\]
Summation gives \(d\iota_v\Omega\), as required. The three moving fields have support contained in \(\operatorname{supp}v\). Their respective derivative costs are two for \(v_0\) and one for \(w_j\). For one-sided reflected preparations with laboratory and all magnetic data compactly inside a coordinate half-space, the two fixed probes can also be chosen on that side when the rotation axis is chosen parallel to its normal and the Gaussian and coordinates are translated or permuted together to agree with that choice. The rotation-invariant cutoffs and compensating bumps then fit in that half-space, and the compact divergence primitive above fits in a coordinate box there.

One fixed compressible probe cannot give this decomposition on a laboratory with interior. For \(b=L_\rho U\), every \(v=v_0+[w,U]\) with \(v_0,w\) volume preserving satisfies \(\int b L_\rho v\,\Omega=\tfrac12\int w(b^2)\,\Omega=0\). If \(db\ne0\) somewhere in the laboratory, a nonnegative bump times \(\nabla b\) violates this identity. If \(db=0\) throughout its interior, every such bracket has zero weighted divergence there, also a strict restriction. This argument also allows finite sums with the same fixed probe.

## Ordered native reading

Using \([\delta_w,\delta_U]=-\delta_{[w,U]}\), the response to any compact \(v\) is the one-insertion response to \(e(v_0)\) plus, for each \(j\), the difference of the ordered pair responses with strains \((e(U_j),e(w_j))\) and \((e(w_j),e(U_j))\). The two bare spin products commute off the microscopic tensor diagonal. Their surviving antisymmetrization is precisely the local ordered contact there. Iterating the displayed operator identity gives every fixed \(k\)-fold transport as a finite sum of native contact readings of order at most \(2k\). The magnetic profiles and their supports enter none of the tensor coefficients or the decomposition. This differs from the separate nonlinear regional field observable in [the horizontal commutator test](horizontal-ward.md).

What remains for the translation stress is a **single** insertion tested linearly against \(e(v)\) for arbitrary compact \(v\). For the tensor constructed here its force velocity \(D e(v)\) vanishes on every open set where \(v\) is a rigid translation. Two separated positive magnetic bumps can detect a relative translation even when the strain vanishes near both supports, by [the separated-bump test](weighted-volume-ward.md). The two-probe formula requires the indicated pair contacts. A sufficient single-insertion criterion is given by [three translated volume forms](translated-volume-ward.md).
