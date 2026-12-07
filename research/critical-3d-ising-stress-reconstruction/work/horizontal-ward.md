# Two free components of a bulk Ward velocity and one scalar residual

In Cartesian physical coordinates write \(x=(s,t,z)\). Use the window convention and the original nearest-neighbor state of the [foundation](../input/foundation.md). There is a symmetric, centered native tensor of bounded lattice range with one-insertion mixed distributional limits on **all ordinary compact smooth masks**, at every finite magnetic order on every magnetically convergent sequence. For arbitrary smooth compact scalar functions \(f,g\) on three-dimensional space its Ward contact is exact on
\[
 v=f U+g V,\qquad U=\partial_s-s^2\partial_z,\quad V=\partial_t-s\partial_z .
\]
The magnetic sources are arbitrary unchanged compact smooth volume functions, with repetitions and arbitrary overlaps. The elementary tensor alone has a nonzero error for some translations of one separated bulk source. There is a second, shrinking-support version keeping the previously constructed **independent regional charges** as well as these two free components. For example, in two disjoint closed laboratory balls take any number of unrestricted smooth sources. In ball \(i\), let
\[
 v=R_i+f_iU+g_iV,
\]
where \(R_i\) is any infinitesimal rigid motion, independent between balls. The velocity in the exterior can be arbitrary, subject to overall smoothness and compact support. The same tensor gives the full unit contact for **every** such velocity and for all these magnetic words. This version uses the original chamber flux under its plane-integrability hypothesis, in particular on the actual nonzero contact-free selector. The polynomial coefficients in the frame fix physical coordinates, not a change of field normalization or an assumption of translational covariance for the approximants.

## An explicit local decomposition of the Killing equation

Put \(n=(s^2,s,1)\), \(\alpha(v)=n\cdot v\), and \(h=e(v)=(\nabla v+\nabla v^{\mathsf T})/2\) in Cartesian indices. There are differential operators \(D\) (symmetric masks to vectors, order at most two) and \(B\) (scalars to vectors, order at most three) with polynomial coefficients, satisfying identically
\[
                  v=D e(v)+B\alpha(v).                                      \tag{1}
\]
In particular \(B\alpha(R)=R\) for **each** rigid motion \(R\). The following construction fixes both operators without any elliptic inverses.

For a polynomial \(P\) in global variables \((S,T,Z)\) of degree at most three, choose a fixed linear map \(L\) to the six-dimensional space of rigid motions that inverts \(R\mapsto n\cdot R\) on its image. Indeed for \(R=a+\omega\times(S,T,Z)\) its scalar polynomial is
\[
 a_3+(a_2-\omega_2)S+(a_1+\omega_3)S^2
       +(\omega_1-\omega_3 S^2)T+(\omega_2 S^2-\omega_1 S)Z .
\]
The coefficients of \(T,S^2T,S^2Z\) determine \(\omega\); the constant, linear and quadratic pure powers then determine \(a\). Using those same coefficients gives an extension \(L\) to all cubics. If \(J_x^3 b\) is the Taylor polynomial of a scalar function at \(x\), written in these global variables, set \(Bb(x)=L(J_x^3 b)(x)\).

At \(x\) take the infinitesimal rigid motion \(R_x\) matching \(v(x)\) and the skew part of its first derivative. The Taylor polynomial of \(v-R_x\) begins with \(h(x)(y-x)\). Its terms of order two and three are read from
\[
 \partial_i\partial_j v_k
 =\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}
\]
and one more derivative (symmetrize the coefficients for a general mask). Denote this polynomial by \(W_{x,h}(y)\). Define \(Dh(x)=-L(J_x^3[n\cdot W_{x,h}])(x)\). On compatible strains, subtracting this Taylor polynomial from \(J_x^3\alpha(v)\) inside \(L\) leaves exactly \(n\cdot R_x\). Evaluation gives (1). All formulas are local in the mask; constants are bounded on each compact. The third derivative of the scalar is enough even where \(s=0\).

## Original spin insertion and its mixed distribution

Use the positive strain-pairing sign. Write \(G_a=-L_{p,\nu}/(2a^4)\) componentwise for the centered one-site force at \(x=ap\) of [the native force calculation](time-analytic-force.md). With the ordinary cell volume \(a^3\), its mixed response \(G_F\) against \(F=\prod_i X(f_i)\) is the vector density \(\sum_i f_i\nabla m_i\), where \(m_i\) is the true pinned moment with the remaining slots smeared. The cited one-site identity gives convergence uniformly for pinned positions on compacts and a bounded integrated absolute mixed response. It includes the multiple-hit error, the actual window factor and any magnetic covariance contact in this statement for smooth volume tests. In particular the desired strain pairing is \(G_F(v)\).

Take the lattice transpose of \(D_a\), obtained by replacing every mask derivative in \(D\) with centered finite differences, with coefficients evaluated at the force point:
\[
                   T^0_a(h)=a^3\sum_p G_a(ap)\cdot D_a h(ap).             \tag{2}
\]
The transpose is an ordinary symmetric spin tensor per mesh site, supported a fixed number of lattice layers from that site. It does not use the order, source locations or the measured magnetic subsequence. The finite-difference test converges uniformly to \(Dh\) on compacts and is bounded by a fixed compact \(C^2\) seminorm. Thus (2) converges on every mask to \(G_F(Dh)\), of order at most two in the mask. The pinned estimates use a finite common smooth seminorm on bounded magnetic supports at each fixed order, as in the [smooth joint-test construction](free-volume-slot.md). Equivalently the force has its ordinary mixed distribution obtained by integrating a pinned magnetic moment with the compact tests; applying a fixed finite-order operator in its own variable preserves this distribution. The same statement follows directly for joint tests by finite tensor sums and compact smooth seminorm bounds. On \(\alpha(v)=0\), (1) proves the contact.

On arbitrary velocities the residual, with the sign “desired minus measured”, is
\[
             G_F(v)-T^0_F(e(v))=\Lambda_F(\alpha(v)),\qquad
             \Lambda_F=B^*G_F .                                           \tag{3}
\]
Here the star denotes distributional transpose with respect to the physical volume. Thus the vector-valued Ward error is precisely \(n\Lambda_F\). For a compact supported velocity equal to a constant near one positive bump and zero near a separated second one the strain misses both supports. Then (2) gives zero, while the desired relative derivative has nonzero component along their separating direction for small enough bumps on a nonzero regular Yukawa tangent. In particular (3) is an actual scalar obstruction for this candidate.

## Which analytic plane fields allow this local construction?

The same argument characterizes the geometric obstruction for this force-only method. On an open box let a nowhere-zero real analytic covector field \(n(x)\) define the allowed velocities by \(n\cdot v=0\). Suppose no nonzero Euclidean rigid motion is tangent to this field on any open subbox. At each \(x\), the linear maps from the six rigid motions to the jets \(J_x^k(n\cdot R)\) then become injective for some finite \(k\). Otherwise their decreasing kernels in dimension six have a nonzero intersection, and analyticity would give a rigid motion tangent on an open neighborhood. Full column rank persists locally, and finitely many such neighborhoods suffice on a compact. Using the smooth left inverse of each full-rank matrix (its positive Gram inverse times its transpose) gives \(B,D\) as in (1). Jets of \(v-R_x\) of order \(k\) use mask derivatives of order at most \(k-1\) by the Killing identity. A locally finite partition of unity on the resulting *output* formulas combines them. At any fixed compact the resulting orders and all the coefficient bounds are finite. For smooth nonanalytic planes the same positive conclusion holds under the stated finite-jet rank condition itself.

Conversely, if a nonzero rigid field \(R\) is tangent on an open set, take a bump velocity equal to \(R\) near one small magnetic source there and zero near a second source outside the bump. It is an allowed velocity. Choose the first center with \(R(x)\ne0\) and the second so that its displacement has a nonzero component along \(R(x)\). For sufficiently small positive magnetic bumps the relative derivative has strict sign on a nonzero regular tangent. Every finite-order local differential transpose of the one-site force reads zero on the strain, which vanishes in both magnetic supports' neighborhoods. This proves necessity for a force-only differential construction exact on the whole allowed class. Full rank three on any open set would contain such bump translations as well. The rank-two example therefore attains the largest possible pointwise rank for this construction on arbitrary compact coefficients. The regional term below can carry a signal across the empty strain collar.

## Keeping the regional flux

More generally let \(A_a\) be a centered symmetric native tensor having joint one-insertion distributions on the chosen magnetic test class on all ordinary tensor masks. Use a family with a uniform bound in some finite mask seminorm at each fixed magnetic order and compact; this holds, for example, for the fixed-degree [chamber strain tensor](chamber-strain-transport.md). Define one new tensor by
\[
             T_a(h)= A_a(h)+G_a(D_a h)-A_a(e_a(D_a h)).                  \tag{4}
\]
The middle expression uses the cell-volume convention in (2). The last uses centered differences for the strain. All terms act by transposes of deterministic local test operators and enlarge the native support by at most a fixed number of grid layers. Centering and symmetry are preserved. Uniform convergence of the composed smooth tests in each fixed seminorm follows from the centered-difference formulas, including derivatives of polynomial coefficients. The mixed limits are therefore those of (4) with the limiting operators. For the cited chamber construction the same conclusion also follows by applying each finite quadrature and its fixed-order force differences to these smoothly convergent masks on a slow diagonal. With \(r_F(v)=G_F(v)-A_F(e(v))\) the new residual is exactly
\[
                G_F(v)-T_F(e(v))=r_F(B\alpha(v)).                        \tag{5}
\]

Apply this to disjoint closed laboratory balls whose strictly separable subsets and the full set span their indicators, including any two disjoint balls. The chamber theorem permits any number of unmodified smooth profiles per ball. Its exterior force and torque and its finite-degree interior transport give \(r_F(w)=0\) when \(w\) restricts to a rigid motion in each ball neighborhood. If \(\alpha(v)=\alpha(R_i)\) there, \(B\alpha(v)=R_i\) there by locality. This gives the regional assertion. Identities specified only in the balls' interiors extend with the needed finite jets to their closures by smoothness; for the explicit chamber path formula equality of those jets on the closed balls suffices. More generally one can preassign any finite degree \(k\) and require only that \(\alpha(v)\) be a polynomial of degree \(\le k\) on each ball neighborhood. On those balls \(B\alpha(v)\) then has bounded polynomial degree depending only on \(k\); choose the chamber tensor with that degree of velocity calibration before applying (4). No polynomial constraint applies to the two free scalar coefficients. These families include masks whose strains are freely localized within either occupied ball, as well as collars translating one whole ball with the other fixed. The cubic form \(\alpha\) on rigid velocities retains all six chamber charges.

## A single bracket test and a scalar sufficient condition

For any tensor already exact on \(\ker\alpha\) the scalar residual is uniquely determined by testing \(v=b\partial_z\), since \(\alpha(\partial_z)=1\). It can also be measured using the Lie bracket of two allowed velocities. Given compact smooth \(b\), take \(X=bU\), \(Y=\chi V\) with \(\chi=1\) near its support and compact. The identity \([U,V]=-\partial_z\) gives \(\alpha([X,Y])=-b\). Thus agreement of the **same tensor** on these brackets with the true geometric commutator is equivalent to the full translation Ward equation on this test class. The actual regional pullback provides a separate measurement of the geometric side on smooth velocities on the selector; see [the regional deformation bracket](regional-deformation-bracket.md). Separate agreement on \(X\) and \(Y\) alone gives no identity for the tested stress on their bracket, as the two-bump example demonstrates.

For a precise possible correction, \(\partial_z^2\alpha(v)=C(e(v))\), where
\[
                C(h)=\sum_j n_j(2\partial_z h_{zj}-\partial_j h_{zz}).
\]
A single local scalar insertion \(S\) with joint mixed distributions satisfying \(\partial_z^2 S_F=\Lambda_F\) for the residual (3), or its version (5), would complete the tensor by adding \(S(C h)\). This is a sufficient construction with one scalar unknown and ordinary one-dimensional second differentiation. Integrating the known right hand side along a line produces a continuum primitive; establishing a local original-spin representative of such a primitive, or closing the bracket test for a better candidate, is the outstanding step.
