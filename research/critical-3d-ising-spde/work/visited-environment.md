# Spin pinning and the range of a Langevin response path

Author derivation, 2026-11-30. The mass of paths avoiding a set of sites is bounded above by the unexplained variance of the original magnetization after observing the spins on that set. For a predetermined sparse plane this places a fixed amount of response at interior visits to the plane under both the zero and applied fields. For a predetermined three-dimensional sublattice it places the signed susceptibility loss on paths through many distinct sites of the actual applied field. On the current-selected scales the number can exceed \(R^{2/3}\) while both roots lie off the sublattice. The magnitude of that loss still comes from the static four-point estimate.

## Trace on the visited site

Start in a finite connected free box, with site/edge lift \(Q\), columns \(\ell_i\), \(B=Q^\mathsf TQ\), and \(c_a\) supported on site rows with entries \(a_i/s\). Write \(k w\) for the physical field, \(Y=a\cdot\sigma\) for the readout with \(a\ge0\), \(\rho_k\) for the stationary diffusion law, \(\mathcal H_k=-\mathcal L_k\) for its scalar generator with positive sign, and \(v_i(z)=\operatorname{sech}^2(\ell_i\cdot z)\). Let \(\Theta_k\) be the positive response measure with at least one visit, and \(V_k=\Theta_k(1)=\operatorname{Var}_{\mu_k}Y\). It includes a nearest-neighbor site sequence \(i_1,\ldots,i_n\), allowing repeated sites, and times \(0<u_1<\cdots<u_n<t\). [Lift and readout](lattice-langevin.md) · [Response measure, equations (1)–(2)](langevin-response.md)

Set \(d_0=u_1,\ d_j=u_{j+1}-u_j\) for \(1\le j<n\), and \(d_n=t-u_n\). Upon integrating out the diffusion, the weight against the product of the \(n+1\) rate-one exponential gap laws is
\[
 a_{i_1}a_{i_n}\prod_{j<n}B_{i_j i_{j+1}}\,
 \langle 1,M_{v_{i_1}}e^{-d_1\mathcal H_k}M_{v_{i_2}}\cdots
        e^{-d_{n-1}\mathcal H_k}M_{v_{i_n}}1\rangle_{\rho_k}.         \tag{1}
\]
Here \(M_g\) is multiplication by \(g\). Stationarity and the Markov property give this identity. A test function of any individual observed mark \(v_{i_j}(z_{u_j})\) multiplies the corresponding insertion by that function. The two outer gaps are therefore independent rate-one exponentials conditional on the interior record, including the sampled marks. For an unmarked site sequence and interior times the field likelihood is the ratio of the two stationary expectations in (1). On records of fixed length \(n\) it is bounded above by \(\exp(Cn)\), uniformly in box and times for \(\|kw\|_\infty\) bounded. Indeed \(\mathbb E_k\log v_i\ge-2\mathbb E_k|\ell_i\cdot z|\ge-C\), since the conditional Gaussian has variance \(B_{ii}\) and mean \((B\sigma)_i+kw_i\) bounded in absolute value. Jensen bounds the expectation of the product below by \(e^{-Cn}\), and the product is at most one.

Integrate the internal gaps. On \(\bigoplus_{i\in\Lambda}L^2(\rho_k)\) put \(T=(I+\mathcal H_k)^{-1}\), acting identically on every site component, and write \(M\) for diagonal multiplication by \(\sqrt{v_i}\). Then
\[
 K=MBTM,\qquad f_a(i,z)=a_i\sqrt{v_i(z)},\qquad
 \Theta_k(n)=\langle f_a,K^{n-1}f_a\rangle .                         \tag{2}
\]
The formula includes \(n=1\). The site matrix \(B\) acts on indices only, commutes with \(T\), and is positive definite. Thus \(K\) is positive semidefinite, compact, self-adjoint, and positivity preserving. Compactness follows from the finite-dimensional confining diffusion's compact resolvent. The kernel of \(T\) is strictly positive. The connected site graph, its positive nearest-neighbor coefficients, and \(B_{ii}>0\) make a fixed power of \(K\) positivity improving on all components. The largest eigenvalue \(r_k>0\) is simple, and its eigenvector is positive on every component. Since any nonzero \(a\ge0\) has positive overlap and \(\sum_n\Theta_k(n)=V_k<\infty\), one has \(r_k<1\). [Finite-box compactness and strict positivity](langevin-compensation.md)

For fixed roots \(x,y\) replace the two \(f_a\)'s by \(f_{e_x},f_{e_y}\). The length mass is asymptotic to a strictly positive constant times \(r_k^{n-1}\). The site graph allows every length from \(1+\operatorname{dist}(x,y)\) onward. For \(p>1\), the likelihood retaining only the roots and length has finite \(p\)-moment in the zero-field endpoint bridge exactly when \(r_h^p<r_0^{p-1}\), by summing the ratios of the masses. Equality gives divergence. Finiteness for the whole sequence with all internal times or all its sampled marks requires further estimates.

## Avoiding a set and conditioning the physical spins

For a set \(S\) of sites put \(U=\Lambda\setminus S\) and let \({\rm miss}\,S\) mean that all recorded sites belong to \(U\). From (2),
\[
 \Theta_k({\rm miss}\,S)=\langle f_U,(I-K_{UU})^{-1}f_U\rangle,\qquad
 \Theta_k({\rm hit}\,S)=\langle F_S,\mathcal T_S^{-1}F_S\rangle ,     \tag{3}
\]
where \(f=f_a\), \(F_S=f_S+K_{SU}(I-K_{UU})^{-1}f_U\), and
\(\mathcal T_S=I-K_{SS}-K_{SU}(I-K_{UU})^{-1}K_{US}\). This is the Schur complement of \(I-K\). In particular, on a genuine spatial vertex separator all endpoint terms between opposite components of \(U\) must occur in the second term.

The comparison with the original spins is
\[
 \boxed{\quad \Theta_k({\rm miss}\,S)
       \le \mathbb E_{\mu_k}\operatorname{Var}(Y\mid\sigma_S),\qquad
 \Theta_k({\rm hit}\,S)
       \ge \operatorname{Var}_{\mu_k}\big(\mathbb E[Y\mid\sigma_S]\big).\quad}  \tag{4}
\]
To prove it, use vector fields on the original site/edge diffusion coordinates and form the killed derivative operator
\[
 A_S=\mathcal H_k\otimes I+I-\sum_{i\notin S}v_i\ell_i\ell_i^\mathsf T.
\]
Keeping only indices outside \(S\) in the Duhamel series gives \(\langle c_a,A_S^{-1}c_a\rangle_{\rho_k}=\tau_a+\Theta_k({\rm miss}\,S)\), with \(\tau_a=\sum a_i^2/s^2\). The scalar generator still uses every spin. The full derivative operator has a strictly positive finite-box gap and \(A_S\) adds a nonnegative potential. [Derivative semigroup and gap](langevin-compensation.md)

Condition the joint spin/diffusion equilibrium on \(\sigma_S=\xi\). Its continuous marginal has density proportional to
\[
 \exp\!\left[-|z|^2/2+k c_w\cdot z+\sum_{i\in S}\xi_i\ell_i\cdot z\right]
                         \prod_{i\notin S}2\cosh(\ell_i\cdot z).
\]
Call this density \(\rho^\xi\), the spin probabilities \(\pi_\xi\), and the pinned scalar generator with positive sign \(\mathcal H^\xi\). Its true derivative operator \(A^\xi\) has the same multiplication potential as \(A_S\). For every common smooth vector test \(g\), its killed Dirichlet form \(\mathcal E_S(g,g)\) and the pinned forms obey
\[
 \mathcal E_S(g,g)=\sum_\xi\pi_\xi\mathcal E^\xi(g,g).
\]
Indeed the derivative energy and Hessian potential are the same integrands against \(\rho_k=\sum_\xi\pi_\xi\rho^\xi\). For clarity one can add \(\lambda I\) to every form and let \(\lambda\downarrow0\). Each true one-form is nonnegative by weighted integration by parts (\(\|dg\|^2+\|d_{\rho^\xi}^*g\|^2\) for a one-form). The discounted inverse tested at the constant gradient \(c_a\) converges to \(\operatorname{Var}_{\rho^\xi}(c_a\cdot z)\), by the scalar gradient intertwining, ergodicity, and the scalar spectral theorem. Conditional on all spins, \(c_a\cdot z\) has the original readout as its mean up to a constant, and Gaussian variance \(\tau_a\). Thus each pinned limit is \(\tau_a+\operatorname{Var}_{\mu_k}(Y\mid\sigma_S=\xi)\). In the variational formula for the inverse, allowing separate test fields \(g_\xi\) increases the supremum. This proves (4) after subtracting \(\tau_a\) and using total variance. Smooth compactly supported vector fields are a common form core in these finite-dimensional Gaussian-tailed laws.

There is also a field sign for a single visited pin. Suppose the field is supported on \(S\), translate \(z\) by writing \(z=z'+kc_w\), and let \(\pi_k\) be the physical spin law on \(S\). The pinned law of \(z'\) is independent of \(k\) for every fixed \(\xi\), since the external tilt only changes the probabilities of these pin states in the spin marginal. Also \(v_i(z'+kc_w)=v_i(z')\) for \(i\notin S\). Hence the avoidance mass at the applied field equals
\[
 \Phi_S(\pi_k)=
 \sup_g\sum_\xi\pi_k(\xi)
   [2\langle c_a,g\rangle_{\rho^\xi_0}-\mathcal E^\xi_0(g,g)]-\tau_a .
                                                                         \tag{5}
\]
It is convex in the pin law and invariant under global reflection of that law, by the change of variable \(z'\mapsto-z'\) in the vector form. For \(S=\{i\}\) and site field \(H\), \(\pi_0=(\pi_H+\pi_{-H})/2\), so \(\Theta_H({\rm miss}\,\{i\})\ge\Theta_0({\rm miss}\,\{i\})\). With \(G\) the zero-field covariance in this box,
\[
 (\Theta_0-\Theta_H)({\rm hit}\,\{i\})\ge V_0-V_H
                                =\tanh^2(H)\,[(Ga)_i]^2.               \tag{6}
\]
The identity follows by tilting the zero-field spin law by \(1+\sigma_i\tanh H\). For multiple pins convexity compares \(\pi_h\) to \((\pi_h+\pi_{-h})/2\). The latter has density \(\cosh(h\,w\cdot\xi)/\mathbb E_0\cosh(h\,w\cdot\sigma)\) relative to \(\pi_0\). Controlling this even reweight is necessary to obtain the same implication from (5) on a plane.

## Interior visit to the predetermined plane

Return to the probe \(a_x=\varphi(x/R)/\sqrt{V_R}\) with infinite-volume variance one, and write \(S_a=\sum_xa_x^2\asymp_\varphi\chi_R^{-1}\), \(u_R=\sqrt{\chi_R/R^3}\). Fix the sparse plane \(P_R\) inside a positive plateau of \(\varphi\), of size \(\asymp u_R^{-2}\) and normalized coefficients \(w_i\asymp u_R\) on the prescribed surface-row-sum scales. Its spin readout \(W=w\cdot\sigma\) has zero-field variance one. For every \(i\in P_R\), an entire cube \(i+[-cR,cR]^3\) lies in a positive plateau for fixed \(c>0\). Susceptibility doubling then gives \((Ga)_i\ge c_\varphi\chi_R/\sqrt{V_R}\gtrsim_\varphi u_R\). Consequently \(\operatorname{Cov}_0(Y,W)\ge c_\varphi>0\). At fixed \(h\), the deleted-domain root identity gives \(e^{-h^2}G^\Lambda_{xy}\le C_{h,xy}^\Lambda\le G^\Lambda_{xy}\) since the applied source has box variance at most one. Regression on \(W\) in (4) yields, for \(k=0,h\),
\[
 \liminf_{\Lambda\uparrow\mathbb Z^3}\Theta_{k,\Lambda}({\rm hit}\,P_R)
 \ \ge\frac{\operatorname{Cov}_{k}(Y,W)^2}{\operatorname{Var}_{k} W}
 \ \ge c_{\varphi,h}>0 .                                               \tag{7}
\]
The normalization and the finite-volume bound use only positive source coefficients. [Plane geometry and susceptibility comparison](spatial-field-screen.md) · [Covariance ratio, equation (4)](langevin-compensation.md)

This mass survives a simultaneous restriction on the roots and clock. The cost of either root in \(P_R\) is at most \(2\sum_{i\in P_R}a_i(Ga)_i=O_\varphi(\chi_R^{-1})\). The cost of a time \(t\le\delta\chi_R\) is \(O_{\varphi,s}(\delta)\) because the response density is bounded by \(\tau_a\). Finally the cost of root separation \(\|x-y\|_\infty\le\delta R\) is at most \(S_a\chi_{\lfloor\delta R\rfloor}\), by Cauchy–Schwarz on each translate of \(a\). On the selected current scales this is \(O_\varphi((\delta+1/R)^{3/2})\) by summing the recorded two-point envelope. Choose \(\delta>0\) small in terms of (7). Both laws then give mass at least \(c'_{\varphi,h,s}>0\) to paths with a genuine interior visit to \(P_R\), both roots off the plane grid, root separation \(>\delta R\), and duration \(>\delta\chi_R\). Equation (7) alone leaves the difference of these two masses undetermined. [Time density bound](langevin-response.md) · [Selected-scale envelope WC4](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

## Coherence of the applied plane field

The plane has equal weights \(w_i=b\asymp u_R\) for \(i\in P_R\). Keep all these sites and their field magnitudes, but take independent signs \(\varepsilon_i\) with common mean \(\theta\in[-1,1]\). For fixed \(h>0\), write \(A(\varepsilon)=1-\operatorname{Var}_{h b \varepsilon}Y\) and \(A(+)=1-\operatorname{Var}_{hW}Y\). Then in the infinite free state on the same surface-row-sum scales,
\[
 \mathbb E_{\mathrm{iid},\theta}A(\varepsilon)
              \asymp_{\varphi,h} \theta^2 A(+)+u_R^2 .                 \tag{7a}
\]
In particular fair signs give a loss of order \(\chi_R/R^3\le C/R\). Their probability of matching a fixed multiple of the known coherent-field lower bound \(d_R\) is \(O(u_R^2/d_R)\to0\) on the selected scales.

For the proof weight the product sign law by \(M_\varepsilon=\mu_0\exp(hb\sum_i\varepsilon_i\sigma_i)\) and normalize, obtaining \(\widehat{\mathbb P}_\theta\). Given \(\varepsilon\), take the actual spin law in that field. Averaging the exponential over the original product signs shows that the spin marginal of this joint law is the Ising model in a uniform plane field \(H_\theta=\operatorname{atanh}(\theta t)\) per site, where \(t=\tanh(hb)\). Given the spins, the signs are independent and
\[
 \mathbb E(\varepsilon_i\mid\sigma)=\frac{\theta+t\sigma_i}{1+\theta t\sigma_i}
                    =\alpha+\lambda\sigma_i,\qquad
 \lambda=\frac{(1-\theta^2)t}{1-\theta^2t^2}.
\]
Here \(\alpha\) is the half-sum of this conditional mean at the two spin values. Put \(g(\varepsilon)=\mathbb E[Y\mid\varepsilon]\). Total variance gives
\[
 \widehat{\mathbb E}_\theta A(\varepsilon)
       =[1-\operatorname{Var}_{H_\theta{\bf1}_{P_R}}Y]
                     +\operatorname{Var}_{\widehat{\mathbb P}_\theta}g . \tag{7b}
\]
The deterministic first term is comparable to \(\theta^2 A(+)\) uniformly in \(\theta\), including zero, by the two-root comparison whose bounds have quadratic dependence on strength near zero, since \(|H_\theta|/b\asymp_h|\theta|\). Global flip treats negative \(\theta\). [Root comparison, equation (1)](source-geometry.md)

The oscillation of \(g\) when one sign changes is at most \(2hb(Ga)_i\le C_{\varphi,h}u_R^2\). Integrate the physical covariance with \(\sigma_i\) along that field change and use the arbitrary-field zero-field bound for each root. Conditional on the spins, tensorization bounds the variance of \(g\) by \(C|P_R|u_R^4=O(u_R^2)\). Changing the spin at \(i\) changes its conditional sign distribution by total variation \(\lambda\le t\); a product coupling bounds the full oscillation of \(\mathbb E[g\mid\sigma]\) by \(C|P_R|t u_R^2=O(u_R)\). Thus the second term of (7b) is \(O(u_R^2)\). For \(|\theta|\le1/2\), \(\lambda\gtrsim_h b\). The sign observable \(X=\sum_{i\in P_R}b(\varepsilon_i-\alpha)/\lambda\) has conditional spin expectation \(W\) and variance at most \(1+|P_R|b^2/\lambda^2=O(u_R^{-2})\), since \(\operatorname{Var}_{H_\theta{\bf1}_{P_R}}W\le1\). Then \(\operatorname{Cov}(g,X)=\operatorname{Cov}(Y,W)\gtrsim_{\varphi,h}1\) in the spin marginal, using (7)'s covariance bound. Regression gives \(\operatorname{Var} g\gtrsim u_R^2\). For \(|\theta|>1/2\), the deterministic term pays this lower bound since \(A(+)\gtrsim_h \sum_{i\in P_R}2b^2(Ga)_i^2\gtrsim_\varphi u_R^2\) by the repeated-root terms and positivity of the fourth kernel. Finally \(1\le M_\varepsilon\le M_+\le e^{h^2/2}\). The middle inequality follows by expanding the product of single-site exponentials and using nonnegative zero-field spin correlations. Since \(A(\varepsilon)\ge0\) by the arbitrary-field root bound, passing between the two comparable sign laws proves (7a). All spin identities use finite support at each fixed \(R\). [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243) · [Fourth kernel and repeated-root identity](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

There is a corresponding signed path estimate under the explicitly weighted sign law. In a finite box the marginal pin law at \(H_\theta\) is the \(\widehat{\mathbb P}_\theta\)-mixture of the pin laws at \(hb\varepsilon\). Thus (5) and total variance give
\[
 \widehat{\mathbb E}_\theta
 [(\Theta_{H_\theta{\bf1}_{P_R}}-\Theta_{hb\varepsilon})({\rm hit}\,P_R)]
                    \ge \operatorname{Var}_{\widehat{\mathbb P}_\theta}g .
                                                                         \tag{7c}
\]
Here the subscripts specify the full field vectors and all normalizations are in that box. For fair signs the reference is precisely the zero-field response, and the lower bound is of order \(u_R^2\) after the box limit. The open signed comparison for the deterministic coherent field in (7) concerns a larger scale.

## Distinct visited sites of the applied field

For a finite set \(I\) and a spin predictor \(W=\sum_{i\in I} b_i\sigma_i\), let \(N_I\) count distinct sites of \(I\) in the response record. Independently retain each element of \(I\) in \(J\) with probability \(q\in(0,1)\). At fixed physical field \(kw\), averaging (4) with the estimator \(W_J=\sum_{i\in J}b_i\sigma_i/q\) gives
\[
 \Theta_k\big((1-q)^{N_I}\big)
 \le \mathbb E_J\operatorname{Var}_{k}(Y-W_J)
 =\operatorname{Var}_{k}(Y-W)
        +\frac{1-q}{q}\sum_{i\in I} b_i^2\operatorname{Var}_{k}\sigma_i. \tag{8}
\]
The first identity on the path side uses a fixed path's probability of missing \(J\), so repetitions of a site count only once. In the variance expansion the centered mask coefficients have zero mean and different sites have zero mask covariance. The physical field is held fixed throughout the thinning. Taking \(q=1/(m+1)\) for \(m\ge1\), the weight on \(N_I\le m\) is at least \(1/e\).

For example, \(I=\operatorname{supp}a,\ b=a\) gives \(\Theta_k(N_I\le m)\le e m S_a\) at every field. Thus most paths visit of order \(\chi_R\) distinct bulk sites in the sense that \(\Theta_k(N_I\le\delta\chi_R)\le C\delta\). On fields of uniformly bounded normalized strength the total mass stays bounded below. The next construction uses the support of the **applied** field itself.

Partition the lattice into cubes of side \(1\le L\le R\) with one anchor \(o\in L\mathbb Z^3\) per cube, and put \(b_o=\sum_{x\ {\rm in\ cube}(o)}a_x\). Write \(I=\{o:b_o>0\}\), \(W=\sum_{o\in I}b_o\sigma_o\), \(B_I=W/\sqrt{\operatorname{Var}_0 W}\), with the normalizing variance taken in the infinite free state. The established neutral-cell infrared estimate and elementary Cauchy–Schwarz give
\[
 \operatorname{Var}_0(Y-W)\le C L^3 S_a,\qquad \sum_{o\in I}b_o^2\le L^3 S_a .
                                                                         \tag{9}
\]
The constant in the first bound can be taken to be \(29/\beta_c\). For each \(R\) take finite free boxes to infinity before varying \(R\). The same-sign-field Loewner comparison ensures \(\operatorname{Var}_{hB_I}(Y-W)\le\operatorname{Var}_0(Y-W)\), including the signed coefficients of \(Y-W\). This comparison holds in every finite free box; its zero-field right-hand side converges to (9). [Neutral-cell flow SD4–SD10](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md) · [Sublattice and signed variance comparison](sparse-tilt.md) · [Loewner deduction from the Ding–Song–Sun inequality, Section 3](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

For \(k=0,h\) now apply field \(kB_I\). By (8)–(9) the cost of \(N_I\le m\) is at most \(C(1+m)L^3/\chi_R\) in the box limit. Each endpoint has mass at most \(a_i(Ga)_i\le C_\varphi/R^3\) at site \(i\), and \(|I|\le C_\varphi(R/L)^3\). For the event \(E_{L,m}=\{N_I>m,\ i_1,i_n\notin I\}\), this gives the signed estimate
\[
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \big|(\Theta_{0,\Lambda}-\Theta_{h,\Lambda})(E_{L,m})
                 -[1-\operatorname{Var}_{hB_I}Y]\big|
 \le C_\varphi\left[\frac{(1+m)L^3}{\chi_R}+\frac1{L^3}\right].       \tag{10}
\]
The same error bound applies to any fixed nonnegative applied field with its own total susceptibility loss on the left, since (8)–(9) use only the zero-field upper bound on the signed prediction variance. In particular the coherent plane's known signed loss also survives the restriction \(E_{L,m}\) for this auxiliary bulk anchor grid.
For the size of the physical loss use \(K_Y(U,U)=-\kappa_0(Y,Y,U,U)\). This is positive semidefinite on all signed linear spin probes \(U\) for positive \(Y\). At zero field,
\[
 K_Y(U,U)=2\operatorname{Cov}_0(Y,U)^2+
          \operatorname{Var}_0U-\mathbb E_0(Y^2U^2)\le3\operatorname{Var}_0U .
\]
Let \(D_R=K_Y(Y,Y)=3-\mathbb E_0 Y^4\). If \(L^3/\chi_R=o(D_R)\), (9) implies \(\operatorname{Var}_0 W=1+o(1)\) and \(K_Y(B_I,B_I)=(1+o(1))D_R\) by the triangle inequality for this seminorm. The finite-strength two-root comparison then gives \(1-\operatorname{Var}_{hB_I}Y\asymp_h D_R\) for fixed \(h>0\). [Positive semidefiniteness and field comparison](spatial-field-screen.md) · [Root estimate, equation (1)](source-geometry.md) · [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243)

On the unbounded current-selected scales \(\chi_R\ge c R^{3/2}\) and \(D_R\ge c_\varphi d_R\) with \(d_R=R^{-2/5}[\log(2+R)]^{-7/5}\). For \(m=o(\chi_R d_R^2)\), \(m\ge1\), choose an integer \(L\) with \(L^3\asymp\sqrt{\chi_R/(1+m)}\). The right side of (10) is \(O(\sqrt{(1+m)/\chi_R})=o(d_R)\). In particular, \(m=\lfloor R^{2/3}\rfloor\) gives error \(O(R^{-5/12})=o(d_R)\). Both endpoints then lie off the applied field and every one of the \(>m\) distinct field sites is an interior visit. A sparser choice \(L^3\asymp\chi_R d_R/\log^2(2+R)\) still retains the entire leading loss on \(>\lfloor\log(2+R)\rfloor\) distinct field sites. In both cases the signed mass on this event is asymptotic to the actual finite-field susceptibility loss in the sense of (10). A lower bound of order one for that mass would give the requested non-Gaussian subsequence. Neither the range bound nor the inherited \(d_R\) controls such a lower bound. [Origin and transfer of the current exponent](langevin-response.md)
