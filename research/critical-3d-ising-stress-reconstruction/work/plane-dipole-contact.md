# An independent Gaussian plane field and the sharp magnetic contact of a normal face

Use the original zero-field critical free cubic model, \(R=1/a\), and the exact window coefficient \(b=b(a)\) of the [foundation](../input/foundation.md). On the coordinate plane through zero let \(A=(\sigma_{0,u})_u\), \(B=(\sigma_{1,u})_u\) and \(B'=(\sigma_{-1,u})_u\). Transverse indices \(u\) have two lattice coordinates. On every actual magnetically convergent sequence, the following strictly local plane insertion has a joint limit with the magnetic field, in all finite moments:
\[
 N_R(f)=R^{-1}\sum_u f(u/R)(B_u-B'_u)
   \ \longrightarrow\ N(f),\qquad
 \mathbb E[N(f)N(g)]=2m_*\int_{\mathbb R^2} fg.
 \tag{1}
\]
Here \(f,g\) are arbitrary real compact smooth plane profiles, \(N\) is Gaussian white noise on the plane, and \(N\) and the full magnetic field are independent. Its physical thickness is two lattice spacings. Its susceptibility-free coefficient is given by the original lattice two-point function,
\[
 M(z)=G(0,z)-G(2,z),\qquad m_*=\sum_z M(z)>0 .
\]
The [linear sharp-time energy calculation](sharp-time-energy.md) proves \(0\le M(z)\le C(1+|z|)^{-3}\) and \(M(0)>0\). Independence in (1) includes smooth bulk fields crossing the plane. In fact the characteristic functions of the plane noise conditioned on the whole middle row converge in \(L^1\) to their deterministic Gaussian values. This gives sharp-time nonlinear magnetic contacts of the original positive face and a comparison with a strictly local spin-flip representative.

## The conditional plane central limit

Given \(A\), the two halves are independent reflected copies of the pinned Ising model. The infinite-volume conditional statement, positivity under arbitrary pinning, and the limiting reveal construction are justified in [the sharp-time proof](sharp-time-energy.md#conditional-halves-and-infinite-row-reveals). Given \(A\), the family comprising the upper spins and the negatives of all lower spins is associated. Each family separately is associated by FKG (reversing the order of every variable preserves association) and the two families are independent. The differences \(\eta_u=B_u-B'_u\) are therefore conditionally associated, have conditional mean zero, and their mean conditional covariance is \(2M(u-v)\). The last identity is exact: the subtracted prediction product is the reflected spin pair by conditional independence. All \(N_R(f)\) have bounded moments of every fixed order uniformly in \(R\). Signed Gaussian domination bounds their moment generating functions by \(\exp(C_f t^2)\): send the coefficient \(R^{-1} f(u/R)\) through the two vertical edges at each column, as in [the row increment estimate](magnetic-face-commutator.md#a-high-moment-estimate-for-the-change-across-one-row).

Tile the transverse lattice by squares \(C\) of side \(L\) sites. First fix \(L\) and replace \(f(u/R)\) throughout a square by its value at the center. The ordinary squared error is \(O_f((L/R)^2)\) by summability of \(M\). Given \(A\), compare the characteristic function of the sum with the product of the block characteristic functions. For an associated family, the absolute covariance of real functions with coordinate Lipschitz constants \(a_i,b_j\) on disjoint coordinate lists is bounded by \(\sum_{i,j}a_ib_j\operatorname{Cov}(Y_i,Y_j)\). Indeed the signed combinations of either function with its dominating linear function are monotone; adding pairs of the association inequalities gives both signs. Real and imaginary parts give the complex bound up to a numerical constant. Telescoping the block factors and then averaging over \(A\) controls the \(L^1\) comparison error in the limit superior by
\[
 C_{f,t}\sum_z M(z)\min(1,|z|/L).
 \tag{2}
\]
For a pair displacement \(z\), the fraction of sites per block crossing to a different block is at most \(\min(1,C|z|/L)\); include complete blocks covering the support. This estimate does not require uniform conditional covariance bounds.

Write \(V_C(A)=\mathbb E[(\sum_{u\in C}\eta_u)^2\mid A]\). For fixed \(L\) these are bounded functions, translates of one function of the pinned row. The row law is mixing under its lattice translations: the original critical plus/minus uniqueness gives decay of correlations of fixed local functions by monotone boundary comparison, then \(L^2\) approximation extends it to all row functions. In particular translations by the block period are ergodic. The slowly weighted block averages of \(V_C(A)\) converge in \(L^2\) to their means times the profile integral, by covariance summation or box approximation. The conditional block sums have absolute bound \(2L^2\); Taylor expansion of each characteristic function with zero first moment thus has a total third-order error \(O_{L,f,t}(R^{-1})\). The independent-block product converges in \(L^1\) to
\[
 \exp[-t^2 m_{*,L}\int f^2],\qquad
 m_{*,L}=L^{-2}\sum_{u,v\in C} M(u-v).
\]
Now \(m_{*,L}\to m_*\) by summability, and (2) tends to zero. This proves the conditional characteristic result. Apply it to arbitrary real linear combinations for the joint version. Conditional polynomial moments also converge in \(L^p(d\mathbb P_A)\) for each finite \(p\): along any subsequence take one further subsequence with conditional characteristic functions converging on a countable dense set and conditional laws weakly converging in probability (equivalently test smooth functions by Fourier integration, then truncate). Truncation errors in any finite \(L^p\) are uniform by conditional Jensen and the ordinary higher-moment bounds. This argument uses the conditional moments of the dipoles themselves, whose conditional means are identically zero.

## Decoupling from ordinary volume insertions

Fix a real smooth compact three-dimensional profile \(h\). Conditional on \(A\), the upper and sign-reversed lower spins form the associated family just used; the part of \(X_a(h)\) on the middle row is constant there. For an upper spin at \((j,v)\), \(j\ge1\), its mean conditional covariance with \(\eta_u\) is
\[
 G(j-1,v-u)-G(j+1,v-u)\ge0.
\]
The same expression holds for the negative of the reflected lower spin. Use the Lipschitz covariance bound for \(\exp(it N_R(f))\) and \(\exp(iX_a(h))\). The proof by monotone majorants also permits shared coordinates. In the sum take absolute values of the profile coefficients, use nonnegativity, and extend the normal sum over \(j\) to infinity. It telescopes, leaving at most \(G(0,v-u)+G(1,v-u)\). The ordinary infrared upper bound makes its sum over a transverse disk of radius \(O(R)\) at most \(C R\), uniformly in \(u\). After summing the \(O(R^2)\) possible \(u\)'s, the averaged absolute conditional characteristic covariance is at most \(C_{f,h,t} bR^2\). This tends to zero by window comparison and the critical susceptibility lower bound, since \(bR^2\lesssim\sqrt{R/\chi_R}\). The conditional noise characteristic function already converges in \(L^1\) to a constant. This proves factorization of the full joint characteristic function on every magnetically converging sequence. Uniform higher moments of both types of fields give the asserted mixed moment convergence. One can include bounded functions of the middle row in the conditional argument; on the [surface-smear selector](regional-deformation-bracket.md#native-surface-smears) this includes the joint limiting sharp-time magnetic traces by approximation. No Gaussianity of the magnetic field has been used.

## All nonlinear sharp-time magnetic words on the positive face

Now use the selector on which the sharp magnetic traces \(S_R(f)=bR\sum_u f(u/R)B_u\) converge in all moments, jointly with volume fields. The uniform surface growth condition supplied by the integer selector in [regional deformations](regional-deformation-bracket.md) is sufficient. Write
\[
 \epsilon_R=bR^2,\qquad s_a=a/\epsilon_R^2.
\]
This is the exact adjustment of the earlier \(\chi_R/R^2\) factor to the fixed window normalization. \(\epsilon_R\to0\), and \(s_a\) stays bounded by infrared and window comparison. Let \(K_a(k)\) be the positive reveal form of [the plane energy construction](sharp-time-energy.md), linear in a fixed smooth compact real transverse mask \(k\) (or \(k=1\)). It has \(K_a(1)=(I-P^2)/(2a)\) in row space, with \(P\) the original Markov transfer. For finitely many \(f_i,g_j\) write \(S_f=(S_R(f_i))_i\), \(S_g=(S_R(g_j))_j\), and denote their limiting traces by \(\varphi_f,\varphi_g\). For real polynomials \(F,G\), including arbitrary powers and overlapping supports, the **full face reading** satisfies
\[
 \lim_a s_a\langle F(S_f),K_a(k)G(S_g)\rangle
 =\frac{m_*}{2}\sum_{i,j}\!\left(\int k f_i g_j\right)
             \mathbb E\big[\partial_i F(\varphi_f)\partial_jG(\varphi_g)\big].
 \tag{3}
\]
Bounded smooth functions with bounded first and second derivatives, or their polynomial-growth versions with these derivatives, obey the same statement.

Here are details of the weighted chain rule. Let \(D_u\) be the orthogonal martingale differences revealing row \(B\) after row \(A\), with any of the allowed orders, and \(VZ=((2a)^{-1/2}D_u Z)_u\). Thus \(K_a(k)=V^* k V\), and \(D_u\) commutes with all middle-row multipliers. Write \(S_f^A\) for the same fields on row \(A\). The one-step signed-gradient bound gives \(\|S_f-S_f^A\|_p=O_p(\epsilon_R)\) for each fixed finite \(p\). Taylor subtraction about \(S_f^A\), uniform trace moments and orthogonality of the \(D_u\)'s give
\[
 \left\|\sqrt{s_a}\,V F(S_f)-
      \sum_i \partial_iF(S_f^A)\sqrt{s_a}\,V S_R(f_i)\right\|_2
       = O_F(\epsilon_R).
\]
Indeed the unscaled Taylor remainder costs \(O(\epsilon_R^2)\) in ordinary \(L^2\), while \(\sqrt{s_a/(2a)}=1/(\sqrt2\epsilon_R)\). The leading terms are uniformly bounded in norm since, conditionally on \(A\), the squared sum of the differences of a linear trace integrates to its conditional variance. Its ratio to \(\epsilon_R^2\) has bounded moments of all fixed orders by the two-row comparison.

In a leading quadratic pairing one can now transfer the factor \(k\) to the linear leg \(S_R(k f_i)\). The [original Ward-normalized weighted one-field estimate](magnetic-face-action.md#moving-the-transverse-weight-onto-the-magnetic-source) bounds \(\|k VS_R(f_i)-VS_R(k f_i)\|_2=o(1)\); the ratio of window to original normalizers is bounded. The extra factor \(\sqrt{s_a}\) is bounded. To multiply this error by possibly unbounded derivatives on row \(A\), truncate those derivatives first. The tail cost is uniformly small by Hölder: the sums of the conditional squared norms of the normalized difference errors are bounded by the conditional variances of the two linear fields divided by \(\epsilon_R^2\), times a constant depending on \(k\). These conditional variances have uniform higher moments. This justifies removing the truncation.

After transferring \(k\), conditional orthogonality sums the reveals exactly:
\[
 \frac{1}{2\epsilon_R^2}
   \mathbb E\!\left[\partial_iF(S_f^A)\partial_jG(S_g^A)
       \operatorname{Cov}\big(S_R(kf_i),S_R(g_j)\mid A\big)\right].
\]
The normalized conditional covariance in this expression equals \(\tfrac12\mathbb E[N_R(kf_i)N_R(g_j)\mid A]\) (for the covariance divided by \(\epsilon_R^2\)). Its convergence to \(m_*\int k f_i g_j\) in finite \(L^p\) was just proved. The remaining middle-row derivatives converge in ordinary moments, yielding (3). All estimates survive averaging over reveal orders. Formula (3) determines the leading nonlinear form including its diagonal magnetic contractions without solving a half-space boundary field equation.

## Two commutators and a strictly local face comparison

There is a preparation-dependent version of (3) for two sharp marks. Put \(M_F=M_{F(S_f)}, M_G=M_{G(S_g)}\). For this assertion take bounded \(C^2\) functions with bounded derivatives and two fixed bounded magnetic preparations strictly buffered in the future and past, for instance exponentials of real smooth bulk smearings, or bounded smooth functions thereof. Denote their row predictions at \(B\) by \(u,v\). The two-commutator reading converges to
\[
 \lim_a s_a\langle u,[M_G,[K_a(k),M_F]]v\rangle
 =m_*\sum_{i,j}\!\left(\int k f_i g_j\right)
     \mathbb E[\overline{F_+} F_-\,
                 \partial_iF(\varphi_f)\partial_jG(\varphi_g)] .
 \tag{4}
\]
To see this, let \(u_0=\mathbb E[u(B)\mid A]\), and similarly for \(v\). The original buffer gives \(\|u(B)-u_0\|_2=O(\sqrt a)\), \(\|Vu\|_2=O(1)\) and \(\|u(B)-u_0\|_4=o(1)\) by boundedness; the first two bounds follow by the spectral estimate for \((I-P^2)P^{2\lfloor h/a\rfloor}\). In the direct-sum norm,
\[
 \sqrt{s_a} V(Fu)=F(S_f^A)\sqrt{s_a}Vu+
       u_0\sum_i\partial_iF(S_f^A)\sqrt{s_a}VS_R(f_i)+o(1).
\]
Indeed the extra product remainder \((u-u_0)(F(S_f)-F(S_f^A))\) is \(o(\epsilon_R)\) by Hölder. Apply this identity to all four products in
\(\langle Gu,K_a(k)Fv\rangle+\langle Fu,K_a(k)Gv\rangle-
\langle FGu,K_a(k)v\rangle-\langle u,K_a(k)FGv\rangle\).
The terms involving \(Vu\) or \(Vv\) cancel by the ordinary product rule after row-\(A\) factors are taken outside the differences. The other two terms are precisely the linear-trace calculation of (3), now with the bounded multiplier \(\overline u_0 v_0\). In its limiting ordinary expectation this may be replaced by \(\overline{u(B)}v(B)\), and the row-\(A\) traces by those on \(B\), using the small increments. Conditional independence at \(B\) then identifies the product with the two original preparations and the sharp traces. This proves (4).

For comparison the Hermitian, transverse-site-local charge \(Q_y\) of [the normal bond face](local-normal-face.md) satisfies the same double-commutator formula with \(m_*\) replaced by
\[
                   c_{\rm flip}=2[\coth(2\beta_c)-G(1,0)]>0
\]
for \(Q(k)=\sum_y k(y/R)Q_y\). Indeed its only off-diagonal entry flips the spin at \(y\), with coefficient \(-\cosh(\beta_c b_y)/(2a\sinh(2\beta_c))\), where \(b_y\) is the sum of the four transverse neighbors. Its double commutator multiplies the negative of that entry by the two readout differences at a flip. Taylor expand each difference to first order in \(bR\), with coefficients \(-2B_y\sum_i f_i(y/R)\partial_i F\) and similarly for \(G\). After multiplying by \(s_a\) the worst summed Taylor error is \(O(bR)\): the leading area normalization is exactly \(R^{-2}\), and all spin factors in the once-buffered entrywise ratio are uniformly bounded. The remaining spin weight is the bounded microscopic function in [the local face, equation (9)](local-normal-face.md#an-ultralocal-double-magnetic-contact). Its smooth weighted planar averages converge in \(L^2\) to their original mean times the profile integral by transverse mixing. Against the bounded preparations and sharp derivatives this yields the displayed coefficient. Hence multiplying the local flip face by \(m_*/c_{\rm flip}\) reproduces the positive plane allocation's whole sharp double-contact measurement (4), patch by patch. Both constants are original-state measurements. This comparison asserts neither equality of the two constants nor preservation of the unit **single** translation commutator after such a rescaling.

The one-step positive plane generator and its row-reveal allocation therefore have a local leading sharp magnetic energy with a calculable normalization on nonlinear words. A finite Ward-normalized remainder, and a local open-face density with the required bulk correlations across all orientations, still require further estimates.
