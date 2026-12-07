# Source-free time motion of the contact-calibrated face

Fix a finite periodic transverse section of side at least seven. Write $s,t$ for the two rows of the symmetric transfer $T$, $a$ for the physical mesh, and $\beta=\beta_c$. Positive entries of $T$ permit an entrywise ratio, not a matrix quotient. Start with the Hermitian site operator $Q_y$ of [the bond-derivative construction](local-normal-face.md). Subtracting or adding a real row function preserves its exact commutators with all diagonal probes. In particular consider the explicit completion
$$
 \widehat Q_y=Q_y+\frac{C}{4a S} g_y(Z),\qquad
 g_y(s)=e^{-2\beta s_y b_y(s)},\qquad b_y(s)=\sum_{z\sim_\perp y}s_z,
 \quad C=\cosh(2\beta),\quad S=\sinh(2\beta).
$$
This choice simplifies the equation of motion. It is a different diagonal choice from the cubic trace subtraction and can be centered by a scalar in each case.

## A two-row identity for moving a patch

In the original stationary path distribution, moving a row insertion to the other end of one empty transfer step gives $[Q,T]$ with the indicated orientation. Its mixed moment is obtained by multiplying the path by $[Q,T](s,t)/T(s,t)$. The site flip satisfies $T(s^y,t)/T(s,t)=e^{-\beta s_y b_y(s)-2\beta s_y t_y}$. With $p_y(s)=s_y g_y(s)$ one obtains
$$
 4a\,\frac{[\widehat Q_y,T](s,t)}{T(s,t)}
      =p_y(s)t_y-s_y p_y(t).
 \tag{1}
$$
Indeed $4a[Q_y,T]/T=-(g_y(s)-g_y(t))e^{-2\beta s_y t_y}/S$. Expanding the last exponential as $C-Ss_y t_y$ gives (1) after the row addition. Thus the weight for the **time difference quotient** of a patch between buffered sources is $(4a^2)^{-1}$ times the weighted sum of (1)'s right side. It is local on two rows at all transverse sizes. One can instead use any other diagonal completion by including the explicit difference of its row addition from the one above at $s$ and $t$.

Write $e_j$ for the elementary square-free polynomial of the four transverse spins around $y$. The only linear terms of $p_y$ in the spin-monomial basis are $C^4 s_y-C^3S e_1$, since
$$
 p_y=C^4 s_y-C^3 S e_1
      +r_y,\qquad
 r_y=C^2S^2 s_y e_2-CS^3 e_3+S^4s_y e_4 .
 \tag{2}
$$
Consequently for any mask $k_y$ the numerator of the time variation splits exactly as
$$
 \sum_y k_y[p_y(s)t_y-s_y p_y(t)]
 =-C^3S\sum_{\{y,z\}}(k_y-k_z)(s_z t_y-s_y t_z)
   +\sum_y k_y[r_y(s)t_y-s_y r_y(t)].
 \tag{3}
$$
The first sum is over unordered nearest-neighbor edges, with either consistent labeling per edge; its summand is unchanged by reversing both labels. This is a local current on the lateral edges of the face. The second sum is a signed difference of a three- or five-spin function on one row paired with one spin on the adjacent row. These are the only remaining bulk terms in this choice. One may Wick order $r_y$ using the native one-row moments. Its resulting linear coefficients are supported on the central site and four neighbors, with identical neighbor coefficients by square symmetry. They only change the coefficient of the same edge current. All these statements are finite-mesh identities.

At $k=1$ on a periodic section, the edge current vanishes exactly. Any diagonal change, however nonlocal, only adds a row coboundary $d(s)-d(t)$ to the entrywise ratio. It cannot cancel a mixed Walsh coefficient. For example the monomial $t_y\,s_y\prod_{z\sim_\perp y}s_z$ has coefficient $S^4$ in (3). No other center in the first part of the residual has singleton $t_y$, and its time reversal has five spins on the $t$ row. Thus no row-diagonal completion of this calibrated whole-plane charge commutes exactly with $T$ on these finite sections. More generally if all the *exact*, site-resolved commutators with every $Z_z$ are kept as row matrices, two possible completions differ only by a row diagonal, since the joint eigenspaces of all the $Z_z$ are one-dimensional. This obstruction concerns finite-mesh row matrices. Suppression of a signed mixed coefficient on physical magnetic states is a separate question.

Equation (3) applies in the infinite free state to compact patches by cylinder exhaustion. Its magnetic tests retain the factor $(4a^2)^{-1}$ for time motion; simply bounding each spin monomial by one loses that normalization. Under time reflection the residual changes sign, so identical reflected preparations cannot detect it. A first nontrivial conservation test uses non-reflected magnetic preparations with two distinct time heights and a nonconstant mask, or vacuum and two smooth sources on the same side. One must bound the signed remainder, or represent it as a further local side current and a diagonal time difference with controlled magnetic matrix elements. The [folded-bond estimate](vacuum-response.md) provides separate original-law information about the vacuum-to-two-source response of the cubic bond choice. The [separated-pair calculation](pair-locality.md) diagnoses a different obstruction for the positive reveal charges. Neither obstruction identifies the two choices' whole-plane limits.
