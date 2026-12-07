# Smooth-window response to the periodic bond pattern

This calculation uses the homogeneous infinite-volume critical state on the fine lattice, with \(N=2R\), and the full probes of [the decorated bridge](decorated-bridge.md). Normalize the probe coefficients by the fixed unperturbed \(b_N=V(1/N)^{-1/2}\). Write \(X=b_N\sum_x\psi(x/N)\sigma_x\), so \(\mathbb E X^2=1\), and \(\xi_i(y)=\sigma_y\sigma_{y+e_i}\). Choose a nonnegative \(C^\infty_c\) bond cutoff \(\rho\) equal to one on a neighborhood of the support of \(\psi\). For fixed \(N\) the perturbations below involve finitely many edges, so their derivatives are obtained by finite exponential reweighting of this same Gibbs state. Torus or free-box exhaustion at fixed \(N\) gives the same cumulants. The proof uses exact translation invariance after exhaustion. It gives no derivative for an uncut modulation on the whole infinite lattice.

## Nonzero total momentum

For fixed lattice momenta \(q_j\) modulo \(2\pi\mathbb Z^3\), orientations \(i_j\), and fixed smooth compact cutoffs \(\rho_j\), define
\[
 E_j=\sum_y e^{iq_j\cdot y}\rho_j(y/N)\xi_{i_j}(y).
\]
Let \(O_N\) be a fixed polynomial of finitely many smooth compact normalized spin probes, or their joint characteristic observable with fixed real parameters. For fixed order \(d\ge1\),
\[
 \sum_{j=1}^d q_j\ne0\pmod{2\pi\mathbb Z^3}
 \quad\Longrightarrow\quad
 |\kappa(O_N,E_1,\ldots,E_d)|\le C_{M} N^{-M}
 \quad\text{for every }M>0.                                      \tag{1}
\]
The cumulant is multilinear, with no conjugation convention for complex modes. Constants may depend on the fixed momenta, order, cutoffs, probes and \(M\).

Choose a coordinate direction \(e\) on which the total momentum has a nontrivial phase. Expand the energies in their positions. Simultaneously translating all those positions by \(e\) multiplies the plane wave by \(z=\exp(i\sum_j q_j\cdot e)\). Discrete summation by parts \(r\) times divides by \(|1-z|^r\). The resulting simultaneous differences act on the cutoffs and, by stationarity, on the oppositely translated probe. A difference of order \(l\) of a translated probe is \(O(N^{-l})\) in every fixed \(L^p\): interpolate the shift continuously inside the smooth test, differentiate \(l\) times, and use the common Schwartz-probe moment estimate for the differentiated tests. For a polynomial or characteristic observable, the product and chain rules give the same bound by Hölder; the imaginary exponential has modulus one. Cumulants are linear in this translated observable and the remaining local spin products are bounded by one. The cutoff factors obey the same difference bounds and restrict the \(d\) positions to \(O_r(N^{3d})\) tuples. The total is at most \(C_r |1-z|^{-r}N^{3d-r}\). This proves (1), including coincident energy edges. For zero total momentum this argument supplies no suppression.

## Six modes and a fixed-variance curvature

Let \(h_\theta-\bar h\) be the centered period-two direction from the decorated construction. For \(A\subset\{1,2,3\}\) write \(\epsilon_A(y)=(-1)^{\sum_{j\in A}y_j}\). Its energy in the cutoff window is
\[
 H_\theta=\sum_{1\le |A|\le2}\epsilon_A(\theta) E_A,\qquad
 E_A=\frac{J_*}{4}\sum_{i\notin A}\sum_y
               \epsilon_A(y)\rho(y/N)\xi_i(y),\qquad
 E_0=\sum_{i,y}\rho(y/N)\xi_i(y).
\]
Indeed a chain edge along \(i\) requires both transverse coordinates to match their respective phase parities. Expanding the two transverse indicators gives exactly three singleton and three two-coordinate momenta. Put \(\overline{(\cdot)}=2^{-3}\sum_\theta(\cdot)\).

First preserve the variance separately at each phase. In the weight \(\exp(t H_\theta+a_\theta(t)E_0)\), choose \(a_\theta(0)=0\) and \(\mathbb E_t X^2=1\) near zero. Let
\[
 A_0=\kappa(X^2,E_0),\qquad
 \lambda=\frac{\kappa(X^4,E_0)}{A_0},\qquad Z=X^4-\lambda X^2 .
\]
The implicit function exists: GKS makes all terms in \(A_0\) nonnegative. Among them, keep pairs \(x=y,\ x'=y+e_i\) with both sites in a plateau where \(\psi=\rho=1\). Each pays \(b_N^2(1-G(e_i)^2)\), and finite energy makes this last factor after \(b_N^2\) strictly positive. Hence \(A_0\ge c b_N^2 N^3\ge c'N^{-2}\) by \(V(1/N)\lesssim N^5\). GKS gives \(\lambda\ge0\). The [corrected Camia–Jiang–Newman theorem](https://arxiv.org/html/2611.09151v1) gives \(\partial_{E_0}(3(\mathbb E X^2)^2-\mathbb E X^4)\ge0\) for this nonnegative probe and nonnegative bond direction. Evaluating at \(\mathbb E X^2=1\) yields **\(0\le\lambda\le6\)**. The finite-box inequalities apply with cutoff support fixed before exhaustion.

Write \(c_A=\kappa(X^2,E_A)/A_0\). By (1) and the polynomial lower bound on \(A_0\), each \(c_A=O_M(N^{-M})\). The first compensated direction is \(B_\theta=H_\theta+a'_\theta(0)E_0=\sum_A\epsilon_A(\theta)(E_A-c_A E_0)\). Twice differentiating the variance constraint gives \(a''_\theta(0)=-\kappa(X^2,B_\theta,B_\theta)/A_0\). Thus for the complete normalized fourth defect \(D_\theta(t)=3-\mathbb E_t X^4\), the phase-averaged curvature is
\[
 \begin{aligned}
 \overline{D_\theta''(0)}
 &=-\sum_A\kappa(Z,E_A-c_A E_0,E_A-c_A E_0)\\
 &=-\sum_A\kappa(Z,E_A,E_A)+O_M(N^{-M}) \qquad\text{for every }M.
 \end{aligned}                                                       \tag{2}
\]
The first equality is exact by orthogonality of phase characters. For the second, \(Z\) has uniformly bounded moments and each energy is \(O(N^3)\) in supremum norm; (1) pays every term containing \(c_A\). Alternatively one can constrain the *phase-averaged* variance with one common \(a(t)\). Then \(a'(0)=0\) exactly and the pooled defect \(3-\overline{\mathbb E_t X^4}\) has curvature exactly \(-\sum_A\kappa(Z,E_A,E_A)\).

For each remaining \(A\), its contribution before the overall minus sign is
\[
 \frac{J_*^2}{16}\sum_{i,l\notin A}\sum_{y,z}\epsilon_A(z)
 \rho(y/N)\rho((y+z)/N)\kappa(Z,\xi_i(y),\xi_l(y+z)).
 \tag{3}
\]
The two incoming momenta add to zero, although each individually has zero cell average. The signed sum over relative displacements in (3) includes the diagonal \(z=0\). Equation (2) eliminates every nonresonant second-order term at the homogeneous endpoint. Control of (3), higher neutral momentum combinations, and the response away from that endpoint is still needed to compare the critical fourth moment at \(R\) and \(2R\).

The neutral sum can also be evaluated after expanding the energy squares. At the homogeneous state \(\mathbb E E_A=O_M(N^{-M})\): the one-edge expectations are constant under translations and the nonzero Fourier coefficient of the smooth cutoff has that bound by summation by parts. Consequently \(\sum_A\kappa(Z,E_A,E_A)=\operatorname{Cov}(Z,\sum_A E_A^2)+O_M(N^{-M})\). In this representation each term with the **same edge twice** has zero covariance exactly, since \(\xi_e^2=1\). For orientations \(i,l\) and relative displacement \(z\), summing the six characters multiplies the two cutoff factors by \(J_*^2/16\) times
\[
 W_{il}(z)=
 \begin{cases}
 4{\bf1}_{\{z_j\ {\rm even\ for\ both}\ j\ne i\}}-1,&i=l,\\
 (-1)^{z_r},\quad r\notin\{i,l\},&i\ne l.
 \end{cases}
\]
Two distinct edges sharing a site therefore give a two-spin observable at their other endpoints, with positive weight \(3\) for a straight two-step path and \(1\) for a corner. The remaining disjoint-edge pairs contribute the signed covariance with four-spin products under \(W_{il}\). This decomposition keeps all relative displacements and all three-dimensional connectivity effects of the original measure.
