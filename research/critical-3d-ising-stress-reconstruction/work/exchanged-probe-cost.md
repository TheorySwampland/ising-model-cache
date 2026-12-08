# A reflected norm cost for concentrating a translation charge in a patch

On any [window-normalized magnetic tangent](../input/foundation.md) with nonzero regular covariance, consider representing the relative translation of two source balls by an original observable in a single empty patch. Orient the balls on opposite sides of the plane \(x_1=0\) and take a patch near this plane. Choose the third coordinate so that the patch is strictly below the lattice reflection plane \(x_3=0\), and choose the probes in the upper half-space. This is an allowed geometry for the [small-patch representation of a whole-plane charge](two-ball-flux.md). The result also applies to an observable anywhere on the negative side of the third-coordinate mirror.

There are two fixed disjoint source balls, a fixed compact smooth solenoidal velocity translating the first in direction \(e_1\) and zero near the second, and constants \(c,\kappa>0\) such that the following holds. For each sufficiently small accuracy \(\epsilon>0\) one can specify at most \(c\log(1/\epsilon)\) **ordinary smooth pairs** with one positive magnetic profile in each ball. If negative-half-space lattice observables \(J_a\) give these Ward readings to asymptotic absolute error at most \(\epsilon\), then
\[
                  \liminf_{a\to0}\|[\Theta J_a]\|_{\rm OS,a}
                                  \ \ge\ c^{-1}\epsilon^{-\kappa}.        \tag{1}
\]
The same bound holds for the Euclidean \(L^2\) norm. For centered representatives it is a standard deviation bound. No same-side magnetic tests, zero-response tests or restrictions on how \(J_a\) is built enter (1). The charge is the one determined by the velocity on the two occupied balls. Its compression into the negative half-space is the support restriction on \(J_a\); the strain of the original compact velocity can surround its translated source. A general local stress integrated over that whole strain need not obey this support restriction.

## A half-turn exchanging the identical probes

Choose \(b=(0,0,h)\), \(R>0\), and a nonzero nonnegative smooth radial bump \(\varphi\) supported in a ball of radius less than \(\min(h,R)/8\). Put
\[
 p_t=b+R(\cos t,\sin t,0),\qquad q_t=b-R(\cos t,\sin t,0),\qquad
 U(t)=[X(\varphi(\cdot-p_t))X(\varphi(\cdot-q_t))] .
\]
For a sufficiently short arc \(I=[-\delta,\delta]\) around zero the two supports stay in fixed disjoint balls in the positive half-space, one strictly on each side of \(x_1=0\). A compact solenoidal velocity \(e_1\) near the first ball and zero near the second can be formed by a localized curl of a vector potential. Its Ward value on this arc is \(A\cos t\) for a nonzero real \(A\). Indeed the vector integral of \(\nabla K(y-z)\) against the two translated radial bumps rotates with their separation, and at zero its first component has strict sign by radial Yukawa monotonicity and the separation of supports. The possible white covariance drops out. The velocity is only used to specify the measured values on \(I\).

In the magnetic OS space \(U(t+\pi)=U(t)\) for all real \(t\) by exchange of the two identical profiles. Moreover \(U\) is bounded and Hilbert-holomorphic in a uniform strip about the real axis. To see this, its Gram kernel \(\langle U(t),U(s)\rangle\) uses two reflected and two unreflected spins. All four positions in its integrals have a common positive separation uniformly over the two real angles. Translate the integration variables with the centers, keeping the original bump weights fixed. The [separated magnetic analyticity](../input/foundation.md) on the resulting compact set extends the Gram kernel to a bounded holomorphic function in a uniform product of angle disks. This step needs no analyticity of \(\varphi\). Real derivatives of \(U\) exist by differentiating the smooth volume tests in the magnetic norms. Cauchy's estimate on the Gram kernel now gives \(\|U^{(j)}(t)\|\le C j! H^{-j}\) for some \(H>0\). Taylor expansion with the real derivative remainder and periodicity yield the stated Hilbert extension and a uniform bound in the smaller strip \(|\operatorname{Im}t|<H/2\).

For any vector \(J\) of norm \(M\), write \(b_J(t)=\langle J,U(t)\rangle\), with the linear argument in the varying slot. The error from the analytic continuation of the measured target,
\[
              E(t)=b_J(t)-A\cos t ,
\]
has sup norm at most \(C(1+M)\) in this strip. Although the true velocity was prescribed only on the short arc, \(E(\pi)=E(0)+2A\) follows from the exact exchange symmetry. Use a rectangle containing \(I\) and \(\pi\) in its interior, contained in that strip, and remove the slit \(I\). Let \(\omega\in(0,1)\) be the harmonic measure of the slit as seen from \(\pi\). Its strict positivity follows, for example, from the maximum principle for the harmonic function with boundary values one on an interior subarc of the slit and zero on the outer rectangle. Applying the subharmonic maximum principle to \(\log|E|\) gives
\[
 |E(\pi)|\le \big(\sup_I|E|\big)^\omega [C(1+M)]^{1-\omega}.             \tag{2}
\]
Thus even fitting the ordered crossed charge alone imposes a positive inverse power cost. The earlier [transverse norm obstruction](preparation-budget.md) also used the zero target on an open collection of same-side preparations.

## A finite magnetic certificate at each precision

It is enough to test the \(n\) first-kind Chebyshev nodes of \(I\). Select a Bernstein ellipse about \(I\) with parameter \(\rho>1\) and closure in the strip. On the ellipse the bound on \(E\) is \(C(1+M)\). Truncating its Chebyshev series at degree \(n-1\) costs at most \(C_\rho(1+M)\rho^{-n}\) on \(I\), by the Laurent expansion under the cosine map. The polynomial interpolation operator at the \(n\) nodes has sup norm at most \(2n\) on the sampled values by the discrete cosine coefficient formula. Consequently if the node errors are at most \(\epsilon\),
\[
       \sup_I |E|\ \le\ C_\rho n\{\epsilon+(1+M)\rho^{-n}\}.               \tag{3}
\]
Choose any \(0<\kappa<\omega/(1-\omega)\) and \(n=\lceil C_0\log(1/\epsilon)\rceil\) with \(C_0\log\rho>1+\kappa\). Were \(M\le\epsilon^{-\kappa}\), (3) would give \(O(n\epsilon)\) throughout the arc. The right side of (2) would tend to zero while \(|E(\pi)|\ge2|A|-O(n\epsilon)\). For sufficiently small \(\epsilon\) this is impossible. The constants depend on the chosen tangent and geometry.

For passage to the original lattice, use the sampled smooth probes at exactly these nodes. The matrix \(G_{jk}=\langle U(t_j),U(t_k)\rangle\) is the limit of the corresponding lattice Gram matrices by ordinary reflected magnetic fourth-moment convergence along the **same** sequence. If the reflected norms of \(J_a\) have a finite liminf, pass to a subsequence attaining it and on which all finitely many measured readings converge. OS Schwarz for every linear combination and Gram convergence make the limiting data a functional on the span of the \(U(t_j)\) with norm bounded by that liminf. Its Riesz vector obeys the continuum node estimates. This proves (1) without assigning a continuum operator to \(J_a\). Equivalently a finite certificate has the value
\[
 \sup_{\alpha\in\mathbb R^n:\,\alpha^T G\alpha\le1}
 \left(\left|\sum_j \alpha_j A\cos t_j\right|-\epsilon\|\alpha\|_1\right)_+ .
\]
It is the least possible norm of a vector fitting the node data to within \(\epsilon\), with infinity allowed when the constraints are inconsistent. Indeed the image of the radius-\(M\) ball under the finite reading map is a compact convex ellipsoid, and adding the closed error cube adds \(\epsilon\|\alpha\|_1\) to its support function. Separation gives the displayed dual formula. Only the measured two- and four-point functions enter it.

In the [array upper construction](mixed-cell-flux.md), the polynomial for a unit cell may be placed below this mirror and its compensating translates may be chosen parallel to it. Applied already to one such cell, (1) shows that the precision dependence of the norm for the unrestricted-profile assertion is necessary.
