# The local Jacobian contact and its independent microscopic noise

Fix the original critical infinite-volume free state, its measured window normalization \(b=b(a)\), and ordinary magnetic products \(F_a=\prod_iX_a(f_i)\) along any magnetic tangent. At a lattice site \(p\) let \(F_p\) denote the involution flipping just that spin, \(N_p=(I-F_p)/2\), and put
\[
 \rho_p=\exp[-2\beta_c\sigma_p\sum_{u\sim p}\sigma_u],\qquad H_p=(1-\rho_p)/2 .
\]
Changing variables under the one-site conditional Gibbs law gives \(\langle H_p F\rangle=\langle N_p F\rangle\). In particular \(H_p\) is a bounded, even, centered function of the site and its six neighbors.

The density transport of a magnetic profile differs from its half-density transport by multiplication with \(-\tfrac12\operatorname{div}v\). The following single tensor supplies this entire difference on any magnetic word:
\[
 J_a(h)=-\tfrac12\sum_p\operatorname{tr}h(ap)\,H_p,\qquad
 \lim_a\langle J_a(h)F_a\rangle
   =-\tfrac12\sum_i M_X(f_1,\ldots,(\operatorname{tr}h) f_i,\ldots,f_n).
                                                                        \tag{1}
\]
Indeed the singleton term of the flip difference is \(b\sum_i f_i(ap)\sigma_p\prod_{\ell\ne i}X_a(f_\ell)\). All further terms have native moment cost \(O_F(b^2)\) per site, so their sum on a compact is \(O(1/\chi_{1/a})\). The singleton site sum is exactly the indicated magnetic product. Together with \(D^{1/2}f=-v\cdot\nabla f-(\operatorname{div}v)f/2\), taking \(h=e(v)\) gives \(D^1 f=-\operatorname{div}(vf)\) as required. This isolates a scalar operator with fixed unit normalization and no fitted contact coefficient. For a white pair \(c\int f_i f_j\), its variation under \(D^{1/2}\) is identically zero by integration by parts. Using the [independent white decomposition](../input/foundation.md), all terms in the half-density response arise by varying the regular unpaired fields and leaving every white pair fixed. In particular (1) gives the full Ward variation on a purely white tangent. In an interacting tangent the remaining half-density response includes the transport of separated sources.

The contact exponentiates. The exact operator \(\exp(\sum_p k(ap)N_p)\) multiplies the coefficient of a spin monomial \(\sigma_A\) by \(\prod_{p\in A}e^{k(ap)}\). Consequently its action on \(F_a\) differs in every finite native \(L^s\) by \(O_{F,k,s}(\chi_{1/a}^{-1})\) from \(\prod X_a(e^k f_i)\). On distinct indices this is exact. Repetitions have at least one pair of equal indices, and summing its two \(b\) factors over a compact costs \(O(b^2a^{-3})\); the other slots have bounded magnetic moments by the positive pairing estimates. Equivalently use the explicit equal-index partition in [finite compressible transport](compressible-spin-transport.md). For \(k\le0\) the exponential is a product of independent genuine site flips with probabilities \((1-e^{k(ap)})/2\). For signed \(k\) the same algebra gives a signed operator. Differentiating any fixed number of parameters \(k=\sum t_j k_j\) in the exact coefficient formula preserves the equal-index bound. Thus the scalar contact has a native prescription at every coincident order.

## A measured central limit for its noise

On real meshes let \(W_a(k)=a^{3/2}\sum_p k(ap)H_p\). Jointly with any chosen magnetic tangent, \(W_a\) converges to centered Gaussian white noise of intensity \(s_*>0\), independent of the entire limiting magnetic field. Its intensity is fixed by expectations at one site and one bond:
\[
 \begin{aligned}
 s_* &= d_0+6d_1,\\
 d_0 &= \big\langle\sinh^2(\beta_c\sum_{u\sim0}\sigma_u)\big\rangle,\\
 d_1 &= \{\cosh(4\beta_c)-1-G(e)\sinh(4\beta_c)\}/4 .
 \end{aligned}                                                          \tag{2}
\]
This microscopic white noise occurs also when the magnetic covariance is contact free. For a fixed compact strain with nonzero trace the ordinary variance of \(J_a(h)\) is asymptotic to \(\tfrac14s_*a^{-3}\int(\operatorname{tr}h)^2\).

For the covariance, a score at \(p\) has mean zero conditional on the other sites. Thus two such scores have zero covariance at distances exceeding a nearest-neighbor edge. At one site the conditional second moment of \(\rho_p\) is \(\cosh(3\beta_c\sum\sigma_u)/\cosh(\beta_c\sum\sigma_u)\), yielding \(d_0\). On a neighboring pair the product of the two flip likelihoods is the joint-flip likelihood times \(e^{-4\beta_c\sigma_0\sigma_e}\); this last factor is unchanged by the joint flip. This gives \(d_1\). It follows exactly that the variance of \(\sum k(ap)H_p\) equals \(s_*\sum k(ap)^2-d_1\sum_{p,e>0}|k(a(p+e))-k(ap)|^2\), with one bond per positive coordinate direction. In particular \(s_*\ge0\).

To see strict positivity, choose a fixed nonzero smooth compact \(k\) and test this sum against \(\sum_p k(ap)(\sigma_p\sigma_{p+e}-G(e))\) for one fixed coordinate \(e\). The pairing is asymptotic to \(2G(e)a^{-3}\int k^2\), since \(N_p\) reads a bond exactly when it contains \(p\). Here \(G(e)>0\). The variance of the bond sum is \(O(a^{-4})\): the crossed Lebowitz bound on two bond products and \(G(z)\le C/(1+|z|)\) bound the row susceptibility of the bonds in a box of diameter \(O(1/a)\) by \(O(1/a)\). These are the [critical free-state bounds](sharp-region-translation.md). If \(s_*=0\), the exact variance above is \(O(a^{-1})\). Schwarz would give a pairing \(O(a^{-5/2})\), contradicting its measured leading order.

For all joint moments, expand a product of \(m\) scores with compact smooth weights and its magnetic word. Connect marks when equal or nearest neighbors. If \(s\) marks are isolated, the score identity replaces all these marks by \(N_{p_1}\cdots N_{p_s}\) acting on the magnetic word alone. Each mark must hit at least one magnetic slot. Expansion with these finitely many sites omitted from the smooth smears gives cost \(O_F(b^s)\) in any fixed \(L^p\), uniformly in the locations, and zero for \(s>n\). The remaining score factors are uniformly bounded. If the other components have sizes \(k_1,\ldots,k_l\ge2\), the number of placements is \(O(a^{-3(s+l)})\). Including the noise normalization the total contribution is
\[
 O\left((ba^{-3/2})^s\,a^{(3/2)\sum_j(k_j-2)}\right).
\]
Since \(b^2a^{-3}\lesssim\chi_{1/a}^{-1}\to0\), only pair components survive.

For a prescribed pairing allow offsets \(z=0,\pm e_i\) within each pair. Restoring independent positions of the distinct pairs includes intersecting or touching pairs at an additional \(O(a^3)\) cost. Each unrestricted normalized pair sum tends in every \(L^p\) to its constant mean, \(d_z\int k_i k_j\). Indeed the bounded local observable \(H_pH_{p+z}\) clusters under lattice translations. A direct bound follows from ferromagnetic association: for bounded local functions \(A,B\), choose linear spin sums \(L_A,L_B\) on their supports with coefficients large enough that \(L_A\pm A,L_B\pm B\) are increasing. Adding pairs of the four association inequalities gives \(|\operatorname{Cov}(A,B)|\le\operatorname{Cov}(L_A,L_B)\), a finite sum of decaying two-point functions at large separation. This proves \(L^2\) convergence of the weighted pair averages, and boundedness upgrades it to every finite \(L^p\). Hölder now permits multiplication with the unchanged magnetic word. Summing the offsets and the pair partitions gives exactly the Wick moments with covariance \(s_*\int k_i k_j\), multiplied by the full magnetic moment. Ordinary finite magnetic source vectors have moment-determinate laws by [the original moment theorem](../input/foundation.md); the product law with a Gaussian vector is likewise determinate by its exponential moments. This establishes joint convergence and independence. For Schwartz tests remove a large compact cutoff using the exact two-point bound \(C a^3\sum|k(ap)|^2\) and its uniform tail estimate. These second-moment bounds also give equicontinuity of the characteristic functionals at zero on Schwartz space and hence tightness of the noise as a tempered random distribution.

The two normalizations in (1) and (2) measure different aspects of the same original spin polynomial. Its unrescaled mixed reading supplies the exact Jacobian contact. Its ordinary fluctuations are of the square root of the number of tested sites, and at that normalization their entire joint limit separates from the magnetic field.
