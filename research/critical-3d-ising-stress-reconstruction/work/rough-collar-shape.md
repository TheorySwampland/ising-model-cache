# One-step shape differentiation of closed regional translations

Fix the original critical free state with the exact magnetic window normalization $b(a)$ of [the foundation](../input/foundation.md). Fix a lattice direction $e$ and allow **any finite lattice set** $D$ in a fixed physical box at mesh $a$, with no bound on its perimeter, number of components or holes. Write $R=1/a$, $v_D=a^3\#D$, and $\chi_R$ for the box susceptibility. Only estimates use $b(a)^2\le C/(R^3\chi_R)$ and $\chi_R\gtrsim R^{4/3}$ from [the sharp-region construction](sharp-region-translation.md). The normalization of the identities below uses $b(a)$ itself.

Copy $\sigma_{p+e}$, respectively $\sigma_{p-e}$, to each output $p\in D$ and leave all other outputs fixed. Let $J(D)=(\rho_D^+-\rho_D^-)/(2a)$ be the centered difference of the two original-law densities. It is a single ordinary spin function supported in a fixed-step enlargement of the **discrete boundary of $D$**. The finite-volume derivation for the [sharp copy](sharp-region-translation.md) works verbatim for arbitrary masks: unused sites, equalities of duplicated outputs and unmatched bonds are all within bounded lattice distance of an edge changing membership in $D$; summing unused spins may couple distinct parts of that collar.

For any fixed product $F=\prod_i X_a(f_i)$ of unchanged smooth compact volume sources put
$$
 g_a(ap)=\sum_i f_i(ap)\frac{m_{a,i}(ap+ae)-m_{a,i}(ap-ae)}{2a},\qquad
 m_{a,i}(ap)=a^{-3}b(a)\langle\sigma_p\prod_{j\ne i}X_a(f_j)\rangle .
$$
On **every actual magnetic tangent sequence**, the smooth pinned functions in [the native force calculation](time-analytic-force.md) give $g_a\to g=\sum_i f_i\partial_e m_i$ uniformly on the box. With these signs $J$ gives the negative of the outward stress flux. The following bounds hold already on the mesh:
$$
 \langle J(D)F\rangle=a^3\sum_{p\in D}g_a(ap)+r_a(D),\qquad
 |r_a(D)|\le C_F\left(\frac{v_D}{\chi_R}
              +\frac{R v_D^{3/2}}{\chi_R^{3/2}}\right).                         \tag{1}
$$
On a fixed box the variation of this error satisfies
$$
 |r_a(D)-r_a(D')|
   \le C_F\big(\chi_R^{-1}+R\chi_R^{-3/2}\big)\sqrt{v_{D\triangle D'}}.          \tag{2}
$$
Thus a macroscopic surface patch can move only **one lattice step** in two separately formed macroscopic collars, and their response difference divided by the step gives the true Ward force on that patch. Both magnetic sources at order two, or every magnetic source at higher orders, may pass through the moving patch without any modification. There is also an exact finite-mesh improvement for two arbitrary site sources.

## Signed increments on arbitrary masks

For every real finitely supported edge array $c$ and fixed finite $q\ge1$ the original Ising law obeys
$$
       \left\|\sum_{p,j} c_{p,j}(\sigma_{p+e_j}-\sigma_p)\right\|_{L^q}
                    \le C_{q,\beta_c}\Big(\sum_{p,j} c_{p,j}^2\Big)^{1/2}.    \tag{3}
$$
Use the full reflection-positive Gaussian domination of the shifted spin-difference partition function, as in [Duminil-Copin, equation (6.7)](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/hdc.pdf) or [Friedli–Velenik, Proposition 10.27](https://www.unige.ch/~velenik/smbook/Reflection_Positivity.pdf). In the nearest-neighbor convention the unshifted energy in the Gaussian-domination weight is $(\beta_c/2)\sum(\nabla\sigma)^2$ up to a constant. In the finite even torus project $c$ orthogonally onto gradient arrays, writing that projection as $\nabla H$. Then $(c,\nabla\sigma)=(\nabla H,\nabla\sigma)$ and $\|\nabla H\|_2\le\|c\|_2$. Shifting by $-t\nabla H/\beta_c$ bounds the moment generating function by $\exp(t^2\|c\|_2^2/(2\beta_c))$. This bound passes to the infinite free state: [Aizenman–Duminil-Copin–Sidoravicius, Corollary 1.4 and Appendix B](https://www.unige.ch/~duminil/publi/Ising3d.pdf) give zero critical magnetization and uniqueness for this interaction in dimension three. Integrating the two-sided sub-Gaussian bound gives (3). It is important here that Gaussian domination sees the *signed* discrete gradient, even on an oscillatory mask.

Put $X_i=X_a(f_i)$, $Y_i(D)=b(a)\sum_{p\in D}f_i(ap)(\sigma_{p+e}-\sigma_p)$, and $X'_i=X_i+Y_i(\mathbb Z^3)$. By (3),
$$
 \|Y_i(D)\|_q\le C_{q,F}\sqrt{v_D/\chi_R},\qquad
 \|Y_i(D)-Y_i(D')\|_q\le C_{q,F}\sqrt{v_{D\triangle D'}/\chi_R}.
$$
The full shift has the stronger $\|X_i-X'_i\|_q\le C_{q,F}a$, by shifting the smooth test and the original magnetic moment bounds. Forward copy maps each $X_i$ to $X_i+Y_i(D)$. Translating the whole input configuration by one site in the expectation of the reverse copy makes its corresponding factor $X'_i-Y_i(D)$. Consequently
$$
       2a\langle J(D)F\rangle=
         \left\langle\prod_i(X_i+Y_i(D))-\prod_i(X'_i-Y_i(D))\right\rangle .    \tag{4}
$$
The constant terms cancel by translation invariance. The terms of degree one in the $Y_i(D)$ give exactly $2a\,a^3\sum_{p\in D}g_a(ap)$: the forward spectators yield the forward pinned difference and the translated spectators yield the backward pinned difference. Every term of degree two contains the factor $\prod X_j-\prod X'_j$ on its spectators, of order $a$ in every fixed finite norm by telescoping and Hölder. Every higher term has at least three masked increments. Applying (3) by Hölder and dividing by $2a$ gives (1), since $v_D$ stays bounded. To get (2), telescope the products of masked increments from $D$ to $D'$. Keep a single difference, of size $C\sqrt{v_{D\triangle D'}/\chi_R}$; the remaining masked factors cost $C/\sqrt{\chi_R}$ each in the fixed box. For degree two retain the extra smooth-shift factor $O(a)$. This proves both estimates. These are ordinary mixed expectation estimates: the common translation used in (4) need not fix a further arbitrary microscopic observable.

## Exact additivity in the two-source sector

For any two sites $p,q$, including $p=q$, write $G(w)=\langle\sigma_w\sigma_0\rangle$. All spatial shapes satisfy the *exact* identity
$$
 \langle J(D)\sigma_p\sigma_q\rangle
     =[1_D(p)-1_D(q)]\,\frac{G(p-q+e)-G(p-q-e)}{2a}.                          \tag{5}
$$
When both or neither sites are moved, forward and reverse expectations coincide; otherwise translation invariance gives the stated sign. Thus additivity, subtraction of holes and cancellation for an arbitrary disjoint partition are exact in the native two-source readings, even one site at a time. In particular $r_a(D)=0$ at this order for all smooth probes. For arbitrary order (4) still has a finite mask expansion at fixed site labels: set $A_i=(\sigma_{p_i+e}+\sigma_{p_i})/2$, $B_i=(\sigma_{p_i+e}-\sigma_{p_i})/2$ and $\epsilon_i=2\mathbf1_D(p_i)-1$. In (4) the two products become $\prod(A_i+\epsilon_iB_i)$ and $\prod(A_i-\epsilon_iB_i)$ in expectation. Only odd products of the $\epsilon_i$ occur, so for even magnetic order $n$ every shape difference of order greater than $n-1$ in disjoint mask changes vanishes identically. This also applies with repeated external site labels since identifying variables cannot increase the degree in the mask bits.

## Deformation at the thickness of one mesh

Let $D'=D\cup E$, $E$ disjoint from $D$. If the empirical measure $\pi_E=(\#E)^{-1}\sum_{p\in E}\delta_{ap}$ tends weakly to a compact probability $\pi$, (2) implies
$$
      \frac{\langle[J(D')-J(D)]F\rangle}{v_E}\longrightarrow\int g\,d\pi
      \quad\text{whenever}\quad
      \frac{\chi_R^{-1}+R\chi_R^{-3/2}}{\sqrt{v_E}}\longrightarrow0.              \tag{6}
$$
In particular, moving an arbitrary fixed-area coordinate face patch of a box out by one mesh, with a patch of planar boundary area zero for sampling, gives $v_E/a\to|P|$. The difference divided by $a$ tends to $\int_P g\,dS$. Its nonlinear error divided by $a$ is $O_F(R^{-1/2})$ under $\chi_R\gtrsim R^{4/3}$; the convergence of $g_a$ requires no rate. One may replace the patch by any irregular lattice addition for which the empirical convergence and size in (6) hold. At two magnetic slots (5) removes the size condition entirely. The mesoscopic requirement at higher orders is a consequence of the available estimate.

The single closed collar $J(E)/v_E$ has the same limit $\int g\,d\pi$ for **every** nonempty sequence $E$ with this empirical limit, down to a singleton, by the stronger volume estimate (1). On a mesh-thick patch this gives a representative of the shape derivative supported within a mesh neighborhood of the patch, even though the difference of the two macroscopic likelihoods can depend on the rest of both boundaries. For a general large $D$, (1) also bounds the magnetic error of replacing its collar by the sum of collars of any deterministic disjoint partition by $C_F v_D(\chi_R^{-1}+R\chi_R^{-3/2})$, independent of the number and shapes of the pieces. The measured derivative is a force on the deformed region. A traction density whose oriented flux supplies the undifferentiated macroscopic closed charge would require the remaining local stress construction.
