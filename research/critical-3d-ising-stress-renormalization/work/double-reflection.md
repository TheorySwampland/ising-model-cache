# Double-reflection sign of the midpoint shear

For opposite endpoints of a mesoscopic pair, the true two-source response obeys a sign rule after spatial projection onto one shear component. For two classes of smooth external probes this pays one side of the quadratic bound on the **connected** shear, including the endpoint midpoint cancellations. The other side still has only the first-order bound. No hypothesis on a scaling limit is used.

## Fold the two planes together

Fix two perpendicular cubic-lattice reflection planes through a lattice midpoint $x$, either the coordinate planes normal to $e_i,e_j$, or the diagonal planes with normals $e_i+e_j,e_i-e_j$. Work first in a symmetric finite free box (or a large cube invariant under these reflections). Each nearest-neighbor bond stays in a closed quadrant, since its normal coordinates in the unnormalized integral convention change by at most one. The reflections generate a four-element group $H$. For a site orbit represented in one quadrant write its four spins as $s_{\epsilon_1\epsilon_2}$, with repetitions on a wall. Let
$$
 \phi_\ell=\tfrac14\sum_{\epsilon_1,\epsilon_2=\pm1}
   \epsilon_1^{\ell_1}\epsilon_2^{\ell_2}s_{\epsilon_1\epsilon_2},
 \qquad \ell\in\{00,10,01,11\}.
$$
Use the gauged characters $a=\phi_{00}, b=\phi_{10},c=\phi_{01},d=-\phi_{11}$. Each orbit reference measure (fair independent physical spins, before bond weighting) has nonnegative monomial moments in these four variables. On a full orbit with product of the four spins $+1$ exactly one character is $\pm1$. With product $-1$, all four gauged characters have absolute value $1/2$ and their signs are uniform among the eight sign vectors of product $+1$. Their conditional monomial expectations are zero unless all exponent parities agree, when they are positive. In the single-active sector a monomial confined to that character has nonnegative even moments and zero odd moments; the same single-active representation applies on a wall (two independent signs, two available characters) and on an intersection (one available character). Distinct orbit reference measures factor.

Sum the bond interaction over each bond orbit. It is a positive multiple of $\sum_\ell\phi_\ell(p)\phi_\ell(q)$, for representatives $p,q$ lying in the same closed quadrant; when a bond has a stabilizer, divide by its positive multiplicity. In particular there is no negative coupling from the $11$-character gauge. Boundary characters that do not exist vanish identically. Expand each exponential in its Taylor series. The preceding one-orbit positivity gives
$$
 \mathbb E\,\prod_{z,\ell} \big( a_z,b_z,c_z,d_z\big)_\ell^{n(z,\ell)}\ \ge0                    \tag{1}
$$
for every finite list of nonnegative integer powers. This is positivity of moments; no positive association of these four fields is asserted. The finite-volume argument passes to the symmetric infinite free state.

## A signed angular channel

Let $v$ be in the positive normal quadrant and let $z_\pm$ be the two endpoint orbit representatives. Their two nonnegative normal coordinates agree (those of $v$), and their unrestricted remaining coordinates are those of $x\pm v$. Define the orientation projection of the pair about $x$ by
$$
 Q_x(v)=\tfrac14\sum_{h\in H}\chi_{11}(h)\,\sigma_{x+h v}\sigma_{x-h v}.
$$
It has zero mean by reflection. Character orthogonality gives the explicit sign
$$
 Q_x(v)=-(a_+d_-+d_+a_-+b_+c_-+c_+b_-).                                      \tag{2}
$$
This works also when $z_+=z_-$ or a normal coordinate vanishes. For $x$ at the origin of the two normal coordinates, take magnetic tests with definite characters $\ell$, with nonnegative coefficients in the chosen open quadrant; on the boundary require the same nonnegativity for the allowed characters. The test $F_\ell=X_a(f_\ell)$ is a nonnegative linear combination of its gauged characters times $(-1)^{\mathbf 1_{\ell=11}}$. Identical normalization at reflected sites gives exact multiplicities also on a wall. From (1)–(2),
$$
 \langle Q_x(v) F_{10} G_{01}\rangle\le0,\qquad
 \langle Q_x(v) F_{00} G_{11}\rangle\ge0.                                \tag{3}
$$
More generally, a nonzero product must have total $H$-character $11$ and even spin parity; its sign after multiplying by $Q$ is $(-1)^{1+\#\{\ell_i=11\}}$ for such quadrant-nonnegative profiles. This uses the true magnetic measure and includes all its connected cumulants. Any nonnegative weighted sum of (3) over the first-quadrant displacement variables keeps the indicated sign. Under the coordinate-plane choice it measures the off-diagonal shear. Under the perpendicular diagonal planes it measures the difference of diagonal components.

The tests need not concentrate at the plane. For example take a positive smooth bump compactly supported strictly inside the chosen quadrant and give the four reflected copies the prescribed character signs. Two such test orbits can have fixed positive mutual separation. For distributional smearing in $x$ one can translate both smooth probe patterns with the midpoint and use any nonnegative compact weight; these are legitimate joint tests of the mixed density. If the external tests are held fixed, (3) applies at their actual reflection midpoint.

## A quadratic one-sided estimate at the original normalization

Let $b\ll R$, $|v|\le Cb$, and $u_R=\chi_R/A_R$. Write $Q_x^c(v;F,G)$ for the same character projection applied to the four-point cumulant. The difference between the left sides of (3) and $Q_x^c$ consists of the two cross pairings. For the first external choice, the single-root magnetic profiles $H_f(y)=\langle\sigma_y F\rangle$, $H_g(y)=\langle\sigma_y G\rangle$ vanish on their respective odd wall. Moving microscopic translations onto the smooth magnetic windows gives uniform derivative bounds $|\partial_{y}^k H|\le C_k R^{-k}u_R$ in the smooth extension of the root profile. Thus at either endpoint $|H_f|\le C(|v\cdot n_1|/R)u_R$ and $|H_g|\le C(|v\cdot n_2|/R)u_R$ for the two orthogonal unit normals $n_1,n_2$. For the second external choice, the $11$-profile is odd in both coordinates and has bound $C|v\cdot n_1||v\cdot n_2|u_R/R^2$ by its mixed derivative. The $00$-profile is bounded by $Cu_R$. For diagonal walls one uses the smooth extension from moving the root to a **fixed lattice site** and translating the smooth test by the real displacement; this extension commutes with the point-group symmetries at the fixed midpoint.

Consequently on the native measure
$$
 Q_x^c(v;F_{10},G_{01})\le
 C u_R^2\frac{|v\cdot n_1||v\cdot n_2|}{R^2},\qquad
 Q_x^c(v;F_{00},G_{11})\ge
 -C u_R^2\frac{|v\cdot n_1||v\cdot n_2|}{R^2}.                       \tag{4}
$$
In particular the positive part in the first inequality and negative part in the second obey a genuine two-increment bound; the previously available absolute bound was only $O(b/R)$ in units of $u_R^2$. The odd profiles vanish exactly at the specified midpoint walls, including when both source supports are separated from the stress test. The nonnegative one-sided bound extends to smooth nonnegative displacement averages on each such shell. A Ward kernel with sign-changing radial coefficients cannot be multiplied indiscriminately into (4): its positive and negative radial pieces require the corresponding opposite estimates. The uncontrolled sign can still carry an $O(b/R)$ anisotropic response. The physical Ward amplitude has not been proved by the sign rule.

## Physical sign, an improvement, and a calibration obstruction

For a unit-normalized Gaussian scalar with one Yukawa covariance $G_m$, take the midpoint as the origin in the two normal coordinates. Write $U_f=G_m*f$. For nonzero quadrant-nonnegative $F_{10},G_{01}$ supported away from the midpoint, $A=\partial_1 U_f(x)>0$ and $B=\partial_2 U_g(x)>0$. For $F_{00},G_{11}$ of the same positivity type, $C=U_f(x)>0$ and $D=\partial_1\partial_2U_g(x)>0$ if the remote support is interior to the quadrant. These strict signs follow by summing over reflected source points: the first derivative of the decreasing radial kernel has the required sign when differentiated in the observation point, and its mixed tangential derivative contains $(G_m''-G_m'/r)y_1y_2/r^2>0$ there. Take a small displacement $v$ with $v_1,v_2>0$ and bounded component ratios, where now $v$ is a physical length. The two cross pairings of $Q_x(v)$, in the two respective channels, are
$$
 -2v_1v_2 A B+o(|v|^2),\qquad +2v_1v_2 C D+o(|v|^2).
$$
Here test slots are smooth, so a standard Taylor expansion suffices even if the pair has components along the common intersection of the planes. In particular $-Q_x(v)/(4v_1v_2)$ has the signs of the canonical off-diagonal shear improved by $-\tfrac14\partial_1\partial_2:\Phi^2:$, giving respectively $AB/2$ and $-CD/2$. Extend the improvement by $-(\partial_i\partial_j-\delta_{ij}\Delta):\Phi^2:/4$ to see that its divergence vanishes. The coefficient $1/4$ here is the one selected by this midpoint product in a Gaussian calculation. Every improvement coefficient $0<\xi<1/2$ gives the same two signs for the corresponding canonical shear minus $\xi\partial_1\partial_2:\Phi^2:$. Hence neither the overall charge nor the improvement coefficient of a general local tensor follows from those two signs.

There is also a positive actual two-pair measurement. Center a second orientation projection $Q_{x'}(w)$ on the same intersection of reflection planes, possibly far along that line, using two distinct magnetic endpoints a fixed macroscopic distance apart. Equations (1)–(2) imply $\langle Q_x(v)Q_{x'}(w)\rangle\ge0$ since the product expands with exclusively nonnegative coefficients in the gauged characters. This persists upon nonnegative radial and angular averaging and shifting centers along their common line. The two endpoint variables of the external $Q$ are correlated by this geometric averaging; it is not an independent smoothing of arbitrary external windows.

For a direct obstruction to calibrating the relative translation from the fixed-reflection shear alone, use the same two planes and take $g_{01}$ to be an odd pair of smooth magnetic windows about the second normal, even about the first. Choose the two supports around $\pm d n_2$ (and invariant under $n_1$ reflection) with $d>0$. For any tangent covariance with a nonzero positive Yukawa part the derivative $\partial_2(K*g_{01})$ is strictly positive at the midpoint and on a sufficiently small neighborhood. A delta component causes no contribution there by disjointness. Choose a nonnegative nonzero $f_{00}$ in this neighborhood, with a fixed buffer to both $g_{01}$ and the midpoint if desired; also choose a $10$-profile $f_{10}$ in this same neighborhood. Set $f_t=f_{10}+t f_{00}$. Exactly on the original lattice, for every $t$ the two-source moment of $Q_x(v)$ with $F_t,G_{01}$ is independent of $t$, including for a nonnegative displacement average at this midpoint. The same holds for the connected response by character parity. But a compact solenoidal displacement equal to $n_2$ on the first window and zero on the second has limiting relative translation contact
$$
 W(t)=\langle\Phi(\partial_2 f_t)\Phi(g_{01})\rangle
     =-t\int f_{00}\,\partial_2(K*g_{01}),
$$
because the $f_{10}$ term is odd under reflection in the first plane. Thus the *identical* anchored shear observable on these real separated probes accompanies strictly positive, zero and strictly negative Ward contacts as $t$ varies. No scalar multiple of this fixed-plane datum calibrates the relative translations for all windows. Spatial integration of all tensor components against the full strain samples other anchors and representations, and is not excluded by this test.
