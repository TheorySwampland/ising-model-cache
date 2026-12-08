# A finite magnetic field observed across an empty collar

Let the actual tangent have independent intrinsic white contact \(c>0\) and regular field \(Y\) with nonzero Yukawa covariance \(K\). Assume \(\int_0^1 r^2 K(r)^2\,dr<\infty\), and write \(X=Y+W_c\). Fix a smooth compact closed surface \(\Sigma\), and let \(U=U_\epsilon\) be its two-sided collar of total width \(\epsilon\). The prescribed real source \(J\) is smooth and compact, with positive clearance from \(\Sigma\). It may have independent components on the two sides. Write \(Z_J=\langle e^{X(J)}\rangle\). Consider the directed magnetic tilt \(W_J=e^{X(J)}/Z_J\) and its spin-flip-symmetric mixture \(W_J^+=\cosh X(J)/Z_J\). The reference law is the original zero-field law.

The leading information about the external field in the measured collar is
\[
\begin{split}
 D_{\rm KL}(\mathrm{Law}_{W_J}(X|_U)\,\|\,\mathrm{Law}(X|_U))
   &=\frac{\epsilon}{2c}\int_\Sigma m_J(x)^2\,dS_x+o(\epsilon),\\
 D_{\rm KL}(\mathrm{Law}_{W_J^+}(X|_U)\,\|\,\mathrm{Law}(X|_U))
   &=\frac{\epsilon^2}{4c^2}
       \int_{\Sigma^2} A_J(x,y)^2\,dS_xdS_y+o(\epsilon^2),                  \tag{1}\\
 m_J(x)&=\langle Y(x)W_J\rangle,\qquad
 A_J(x,y)=\langle Y(x)Y(y)(W_J^+-1)\rangle .
\end{split}
\]
The second formula also gives the relative entropy of the directed tilt on the **spin-flip-invariant observations** of the collar. Its density on that subalgebra is precisely the conditional expectation of \(W_J^+\) given the collar because the reference law is symmetric. Here the displayed regular moment densities are defined by smearing and continuous away from coincident labels. Both coefficients are strictly positive for a nonzero source of one sign. The small parameter is the collar width; there is no smallness assumption on the magnetic field strength.

## Summing the cross-connection estimates in a true tilted law

Use the switching and Gaussian-reference Wiener-chaos argument for [a fixed exterior word](thin-collar-prediction.md). We give the estimates needed before removing the degree cutoff. Let \(M=|U|\), \(B=\|K(x-y)\|_{L^2(U^2)}\), and \(\rho=M+B=O(\sqrt M)\). Put \(h(x)=\int K(x-z)|J(z)|\,dz\), bounded on a fixed collar by clearance. Let \(V=\langle X(|J|)^2\rangle\); it includes the independent white spectator contractions. A partial pairing of \(k\) internal regular labels consists of \(m\) disjoint pairs and \(\ell=k-2m\) singletons. Its weight is the product of the \(m\) internal covariances and the \(\ell\) factors \(h(x_i)\).

For odd \(k\), the absolute moment coefficient of \(W^-_J=\sinh X(J)/Z_J\) is at most \(e^{V/2}/Z_J\) times the sum of the partial-pairing weights with \(\ell\ge1\). For even \(k\ge2\), the centered coefficient of \(F_J=W_J^+-1\) is bounded by that same sum with each weight multiplied by \(\ell\), restricted to \(\ell\ge2\). For the odd estimate expand the real exponential and use the ordinary moment pairing bound on every coefficient. A singleton has to pair to an external slot and the unused external pairs sum to \(e^{V/2}\). For the even bound switch one cross connection in the covariance of the internal and external even words before applying the moment pairing bound. In the resulting crossed pairings one of the \(\ell\) cross edges is distinguished. This removes the \(\ell=0\) term *before* summing the exponential series. External white contractions are among the unused external pairs. Absolute smears justify the estimates for signed \(J\). This proof gives uniform bounds on bounded source families with common compact support and clearance.

The \(L^2(U^k)\) norm of one weight is at most \(B^m(\|h\|_\infty\sqrt M)^\ell\), and the number of weights at this \(\ell\), divided by \(\sqrt{k!}\), is at most \(2^{k/2}/\sqrt{\ell!}\). Indeed this quotient is \(\sqrt{\binom{k}{\ell}}(2m-1)!!/(\sqrt{(2m)!}\sqrt{\ell!})\). After summing \(\ell\), the normalized norms are bounded by \(C_J^k\sqrt M\,\rho^{(k-1)/2}\) in odd degree and \(C_J^k M\,\rho^{(k-2)/2}\) in even degree, increasing \(C_J\) if needed. The leading densities \(m_J,A_J\) are bounded even when the two collar labels approach each other. At distinct fixed internal labels their continuity follows by the uniformly summable pairing estimates and continuity of each smeared regular moment: external collisions can be discarded first and restored by the integrable pairing bounds and the independent white pair terms.

Use unit white noise on \(U\) as reference for \(X|_U/\sqrt c\). Write \(d\) for the observed zero-field density and \(h_-,h_+\) for the signed densities with exterior weights \(W_J^-\) and \(F_J\). In the notation of the [collar prediction proof](thin-collar-prediction.md), for each fixed \(p\ge2\) Gaussian hypercontractivity and the preceding bounds give
\[
 \|d-1\|_p=O_p(\rho),\quad
 \|h_- -c^{-1/2}I_1(m_J)\|_p=O_{p,J}(\sqrt M\,\rho),\quad
 \|h_+ -(2c)^{-1}I_2(A_J)\|_p=O_{p,J}(M\rho).
\]
The densities are identified by the finite-dimensional Hermite generating functions; absolute exponential moments from the magnetic pairing bound justify this identification with the actual uncut tilts. The two conditional predictions in the observed law are \(P_- =h_-/d\) and \(P_+=h_+/d\). On \(d\ge1/2\) replacement of \(d^{-1}\) by one in their squared norm integrals has error \(O(\|h_\pm\|_4^2\rho)\). On \(d<1/2\) the reference and observed probabilities are \(O_p(\rho^p)\) for arbitrarily large fixed \(p\). Conditional Jensen and Hölder there use the finite moments of every order of the two *exterior* weights. These estimates also give \(\|P_+\|_{L^3(\mathrm{obs})}=O(M)\) and \(\|P_-\|_{L^3(\mathrm{obs})}=O(\sqrt M)\). Orthogonality of even and odd observations, the Wiener isometries, and normal coordinates now give
\[
 \|P_-\|_2^2=\epsilon c^{-1}\int_\Sigma m_J^2+o(\epsilon),\qquad
 \|P_+\|_2^2=\frac{\epsilon^2}{2c^2}\int_{\Sigma^2} A_J^2+o(\epsilon^2).
\]
For a density \(1+p\), the error in \((1+p)\log(1+p)-p-p^2/2\) is bounded by a constant times \(|p|^3\) on \([-1,\infty)\). Apply this to \(p=P_-+P_+\) and \(p=P_+\) to obtain (1).

For nonzero \(J\ge0\), GKS gives nonnegative contributions at each order before normalization. At odd order one the contribution \(K*J\) is strictly positive. At even order two, choose two disjoint small balls of positive \(J\) and retain the cross four-point covariance. Its integral is strictly positive at each distinct pair on the surface by the analyticity and GKS argument in [the collar theorem](thin-collar-prediction.md). Negative sources follow by spin flip. Signed sources have the displayed formulas also when a coefficient vanishes.

## Measuring the relative force at all real strengths

Choose any nonzero nonnegative smooth bump \(f\) in one strict half-space with clearance from its plane. Take its mirror image on the other side and translate the two preparations apart by an additional distance \(s>0\). Denote the total source by \(J=t(f+f_s^{\rm ref})\) in coordinates with the first bump fixed. A smooth closed surface may be chosen to surround the first bump with positive clearance from both. The magnitude of the normalized relative-translation Ward reading is
\[
 |q_t(s)|=-\partial_s\log Z_J
 =\frac{\langle u_t,H e^{-sH}u_t\rangle}{\langle u_t,e^{-sH}u_t\rangle}>0
 \qquad(t\in\mathbb R\setminus\{0\}),\qquad
 u_t=[e^{tX(f)}]_{\rm OS}.                                               \tag{2}
\]
This follows from plane reflection positivity and magnetic time translation on the actual tangent. The exponential is in the preparation domain by the uniform magnetic moment bounds. Its nonvacuum component is nonzero: pair against the odd, reflected positive one-magnet test. The order-one term has strict sign by the positive regular covariance and all higher odd terms have the same sign by GKS. The magnetic time semigroup clusters onto the vacuum, so a nonvacuum spectral component yields the strict derivative at every finite \(s>0\). A smooth velocity rigid on each source can implement this separation with strain confined to the collar. Equation (2) then measures its force at the actual finite field, including all magnetic orders.

For a centered, even observation \(T\) of the collar, \(\langle T W_J\rangle=\langle T P_+\rangle\). The minimum **ordinary zero-field variance** subject to this reading equaling \(q_t(s)\) is consequently
\[
  \frac{2c^2q_t(s)^2}{\epsilon^2\int_{\Sigma^2}A_J^2}\,[1+o(1)].          \tag{3}
\]
A centered ordinary magnetic quadratic with kernel \(A_J|_{U^2}\), rescaled to the prescribed reading, attains this coefficient. Its pairing is \(\int_{U^2}A_J^2\); its variance lies between \(2c^2\|A_J\|_2^2\) and \(2(c+B)^2\|A_J\|_2^2\). Approximation by finite products of smooth magnetic smears followed by the same-subsequence native lattice limit uses fixed-stage exponential moment convergence, so it also attains (3) in the iterated shrinking-collar limit. The two positions in this quadratic may be separated along the surface. Polarization gives a joint finite-field Gram matrix with entries \(\int_{\Sigma^2} A_{J_i} A_{J_j}\) for multiple even measurements. This calculation tests what can be recovered from the magnetic algebra of the collar; extra microscopic lattice observables require their own variance analysis.
