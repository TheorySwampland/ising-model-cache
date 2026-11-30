# Removing spin-independent noise from the quartic transport formula

Author derivation, 2026-11-30. In the original nearest-neighbor Langevin lift, the subtracted term \(3\operatorname{Var}(B_2)\) in the quartic transport formula contains at least \(c_{\varphi,s}\chi_R^2/R^3\) of variance from independent site amplitudes that reveal no information about the spins. A local second-order transport removes this contribution from both terms of the signed difference, even in a window at positive macroscopic distance from the source. At the resolution of the magnetization with added Gaussian variance \(\lambda\ge D_R^{1/512}\), the signed local vertex equals \(D_R+O(D_R^2)\) along any Gaussianizing sequence. Its negative part is stretched-exponentially small, and the variance correction is asymptotic to \(3D_R^2/[2(1+\lambda)^2]\) when \(\lambda\) stays bounded. The amplitude \(D_R\) itself still requires an independent lower bound. [Quartic transport identity](transport-quartic.md) · [Underlying spin and diffusion representation](lattice-langevin.md)

## The second variation tested on a quadratic observable

Work first in a finite free box at zero field. Use \(\rho\propto e^{-U}\), \(A=-\Delta+\nabla U\cdot\nabla\), \(C=c_a\cdot z\), \(g=\nabla A^{-1}C\), and \(H=Dg\). The readout is \(Y=a\cdot\sigma\). Write \(\delta v=\nabla U\cdot v-\operatorname{div}v\) for the adjoint of the gradient in \(L^2(\rho)\), acting by rows on tensors. Then \(\delta g=C\), \(\delta H=c_a-U''g\), and
\[
 \delta^2(g\otimes g)=\delta(Cg-Hg)
      = C^2-2c_a\cdot g+U''[g,g]+\operatorname{tr}(H^2)=C^2-B_2 .
                                                                    \tag{1}
\]
All tests of polynomial growth below follow by the finite-box regularity and Gaussian-tail argument used for the original formula. In particular \( \mathbb E B_2=\mathbb E C^2\). For a linear observable \(D=d\cdot z\), two integrations by parts give
\[
 -\operatorname{Cov}_\rho(B_2,D^2)
     =-\kappa_\rho(C,C,D,D)+2\operatorname{Var}_\rho(d\cdot g).       \tag{2}
\]
Indeed \(\operatorname{Cov}(B_2,D^2)=\operatorname{Cov}(C^2,D^2)-2\mathbb E(d\cdot g)^2\) and \(\mathbb E(d\cdot g)=\operatorname{Cov}(C,D)\). Under the joint spin/Gaussian law, \(D=(Q^\mathsf Td)\cdot\sigma+d\cdot\xi\), \(C=Y+c_a\cdot\xi\), with the common Gaussian \(\xi\) independent of the spins. The fourth cumulant in (2) is consequently the original mixed spin cumulant, also for repeated spin labels.

Let \(z_i\) be the **site row**, not the local field \(\ell_i\cdot z\). Given all spins, \(z_i=s\sigma_i+\xi_i\) with independent standard site noises. Thus the variables
\[
 Z_i=z_i^2-(1+s^2),\qquad \nu_s=\mathbb E Z_i^2=2+4s^2
\]
are independent, centered, and jointly independent of the full spin configuration. In fact the absolute values of the site rows in any set \(S\) are jointly independent of \((\sigma,(z_j)_{j\text{ a row outside the site rows of }S})\), since their conditional product law is the same at every spin configuration. Applying (2) to \(d=e_i\) and using \(\sigma_i^2=1\) gives the sign and the exact coefficient
\[
 -\operatorname{Cov}_\rho(B_2,Z_i)
       =2s^2(G_\Lambda a)_i^2+2\operatorname{Var}_\rho(g_i).          \tag{3}
\]
Here \(g_i\) is the site-row component of \(g\). If \(a_i=0\), then even \(C\) is independent of \(Z_i\); (1) gives \(-\operatorname{Cov}(B_2,Z_i)=2\mathbb E g_i^2\).

Let \(P_S\) be orthogonal projection onto the span of \(\{Z_i:i\in S\}\) and put \(B=B_2-\mathbb EB_2\). Bessel's inequality in the joint spin and diffusion space, applied after subtracting the optimal prediction from all the spins, gives
\[
 \mathbb E\operatorname{Var}(B_2\mid\sigma)
 \ \ge\ \|P_S B\|_2^2
 =\nu_s^{-1}\sum_{i\in S}
     [2s^2(G_\Lambda a)_i^2+2\operatorname{Var}(g_i)]^2
 \ \ge\ \frac{4s^4}{\nu_s}\sum_{i\in S}(G_\Lambda a)_i^4.            \tag{4}
\]
For a cube of order \(R^3\) sites inside a positive plateau of \(\varphi\), susceptibility doubling gives \((Ga)_i\gtrsim_\varphi\sqrt{\chi_R/R^3}\) on the whole cube. At fixed \(R\), all these inequalities retain a uniform fraction in sufficiently large free boxes. The last bound in (4) is consequently at least \(c_{\varphi,s}\chi_R^2/R^3\). On the axial record scales one may instead take an exterior cube of order \(R^3\) sites at fixed rescaled positive distance from the support, since the recorded two-point lower bound holds between a small positive plateau and the exterior cube. Thus the exterior estimate applies, in particular, on growing amplitude records admitting this two-point bound. [Plateau susceptibility comparison](transport-quartic.md) · [Exterior cube and record hypotheses](response-intersection.md)

## A local second-order transport and its entropy cost

Add \(t^2 h(z)/2\) to the first displacement \(t g(z)\) and let \(S_h(t)\) be the change-of-variables exponent for \(\mathbb E e^{tC}\). For smooth polynomially bounded vector fields and derivatives, \(S'_h(0)=0\) and \(S''_h(0)=B_2-\delta h\). Put \(J(h)=-\mathbb E S_h^{(4)}(0)\). Using the fourth logarithmic derivative gives
\[
 \begin{split}
 -\kappa_4(Y)&=J(h)-3\|B-\delta h\|_2^2,\\
 J(h)-J(0)&=3\|\delta h\|_2^2-6\langle B,\delta h\rangle_\rho .
 \end{split}                                                        \tag{5}
\]
The deterministic quartic expression changes by the expectation of \(3U''[h,h]+6U'''[g,g,h]+3\operatorname{tr}((Dh)^2)-12\operatorname{tr}(H^2Dh)\), as follows by expanding \(U\) and the log determinant. Formula (5) is valid for nongradient \(h\). Among vector fields with the same divergence the gradient representative \(\nabla A^{-1}\delta h\) has minimum squared norm by orthogonal projection.

The variance in (5) measures an actual local error in transporting to \(\rho_t=e^{tC}\rho/\mathbb E e^{tC}\). For the transported law \(q_t\),
\[
             \mathrm{KL}(q_t\,\|\,\rho_t)=\tfrac18 t^4\|B-\delta h\|_2^2+o(t^4) .
                                                                    \tag{6}
\]
To define a global map rigorously, multiply the displacement \(tg+t^2h/2\) by a smooth cutoff equal to one on \(|z|\le |t|^{-\epsilon}\) and zero beyond twice that radius. In each fixed box take \(\epsilon>0\) small relative to the polynomial growth degrees so the Lipschitz norm of the displacement is below \(1/2\) as \(t\to0\). The map is a global diffeomorphism, and its entropy is exactly \(\log\mathbb E e^{tC}-\mathbb E S_h(t)\) with that cutoff. The cutoff tail contributes \(o(t^4)\) by Gaussian decay. On the inner region Taylor remainders for the log determinant and \(U\) are bounded by \(|t|^5\) times a fixed integrable polynomial. Thus (5) gives (6), with no uniform finite-field expansion in \(R\) required.

Put \(p_i=\ell_i\cdot z\), \(d_i=\operatorname{Cov}(B_2,Z_i)/\nu_s\), and
\[
 h_S(z)=\sum_{i\in S}d_i(z_i+s\tanh p_i)e_i .
\]
This transport acts on site rows only. Since \(\partial_i U=z_i-s\tanh p_i\) and \(\partial_i\tanh p_i=s\operatorname{sech}^2p_i\), one has the pointwise identities
\[
 \delta[(z_i+s\tanh p_i)e_i]=Z_i,\qquad \delta h_S=P_S B .           \tag{7}
\]
Therefore the deterministic quartic term **and** the subtracted three times the variance in (5) each decrease by exactly \(3\|P_S B\|_2^2\). This is the maximum decrease of the entropy coefficient among second-order corrections whose divergence belongs to this given span. Also
\[
 \mathbb E|h_S|^2\le(1+4s^2)\sum_{i\in S}d_i^2
     =\frac{1+4s^2}{2+4s^2}\|P_S B\|_2^2 .
\]
Indeed \(z_i+s\tanh p_i\) is the conditional mean of \(z_i+s\sigma_i\) given \(z\). Thus \(\|\mathbf1_{(0,\lambda]}(A)P_S B\|_2^2\le\lambda(1+4s^2)\|P_S B\|_2^2/(2+4s^2)\) by the inverse energy variational formula. The variance removed in (4) has at most an \(O(\lambda)\) fraction below frequency \(\lambda\), uniformly in the box.

A correction of known size uses only the physical two-point function. Put \(F_i=(G_\Lambda a)_i\) and use \(d_i^0=-2s^2 F_i^2/\nu_s\) in (7) in place of \(d_i\). Denote the resulting field by \(h_S^0\). Equations (3) and (5) give
\[
 \|B\|^2-\|B-\delta h_S^0\|^2
  =\nu_s^{-1}\sum_{i\in S}\big[4s^4 F_i^4+8s^2F_i^2\operatorname{Var}(g_i)\big],
 \qquad \mathbb E|h_S^0|^2\le C_s\sum_{i\in S}F_i^4 .               \tag{7a}
\]
In particular the displacement energy on either cube is at most \(C_{\varphi,s}\chi_R^2/R^3\), while the guaranteed reduction in the variance is at least a constant times this scale. For every \(S\), \(\mathbb E g_i=\operatorname{Cov}(C,z_i)=sF_i+a_i/s\) implies \(\sum_iF_i^2\le s^{-2}\mathbb E|g|^2\). The upper bound \(F_i\le C_\varphi\sqrt{\chi_R/R^3}\) then gives \(\mathbb E|h_S^0|^2/\mathbb E|g|^2\le C_{\varphi,s}\chi_R/R^3\to0\), including the records where the removed term diverges. [Uniform single-site susceptibility bound](spatial-field-screen.md)

On the exterior cube none of this subtraction changes \(\operatorname{Cov}(B_2,F(C))\) for any square-integrable \(F\). In particular the remaining signed order-two test is exactly
\[
      -\operatorname{Cov}(B_2-\delta h_S,C^2)
                   =-\kappa_4(Y)+2\operatorname{Var}(c_a\cdot g).     \tag{8}
\]
The \(D_R\) term in this formula is unaffected by an arbitrarily large removal from (5) when \(\chi_R^2/R^3\) grows along the exterior records.

## Resolving the absolute amplitudes by the number of observed sites

On any fixed set \(S\) let \(\mathcal M_S=\sigma(|z_i|:i\in S)\). Write the orthogonal product decomposition
\[
 \mathbb E[B\mid\mathcal M_S]=\sum_{\varnothing\ne U\subset S} F_U(|z_U|).
\]
It is obtained by expanding the product of coordinate averaging projections and their complements. Each \(F_U\) has mean zero in each coordinate separately. Choose any collection \(\mathcal A\) of the index sets. One can remove \(\sum_{U\in\mathcal A}F_U\) from the second variation by a transport of energy at most
\[
 \delta h_{\mathcal A}=\sum_{U\in\mathcal A}F_U,\qquad
 \mathbb E|h_{\mathcal A}|^2\le
                    \sum_{U\in\mathcal A}\frac{\|F_U\|_2^2}{|U|}.     \tag{9}
\]
This simultaneously decreases both sides of the cancellation in (5) by \(3\sum_{U\in\mathcal A}\|F_U\|_2^2\). The full projection includes the lower bound (4).

For the construction, condition on all spins. In the site rows use the product Gaussian generator with positive sign \(A_\sigma^{\rm G}=-\Delta+(z_{\rm site}-s\sigma)\cdot\nabla\). The function \(F_U\) is centered in each coordinate of \(U\) also under these shifted Gaussians, since their absolute-coordinate marginal is independent of the signs. Its product Hermite expansion thus has a positive index in each coordinate of \(U\), zero indices outside \(U\), and total degree at least \(|U|\). Different index sets have orthogonal Hermite supports. Solve the conditional Gaussian Poisson equation for each \(F_U\), take its gradient in the site rows and zero in edge rows, then sum and condition this vector on \(z\). Gaussian integration by parts conditional on \(\sigma\) proves the first assertion of (9) in the weak sense for the true \(\rho\). Conditional Jensen and the degree bound prove the second. Each term needs only the site rows in \(U\) and \((\ell_i\cdot z)_{i\in U}\), since the conditional spin law on \(U\) given \(z\) is a product with means \(\tanh p_i\). The inverse-energy inequality further gives \(\|\mathbf 1_{(0,\lambda]}(A)\sum_{U\in\mathcal A}F_U\|^2\le\lambda\sum_{U\in\mathcal A}\|F_U\|^2/|U|\). [Gaussian Ornstein–Uhlenbeck eigenspaces, Section 2](https://www.numdam.org/article/AIHPB_2010__46_1_45_0.pdf)

For an \(L^2\) kernel the statements about (5) mean the limit of smooth transport coefficients. Approximate it in the product absolute-amplitude law by finite sums of products of smooth bounded even single-site functions, centered in each active coordinate. These are dense by product density and conditional centering. Smooth compactly supported even factors before centering give conditional Gaussian Poisson gradients with polynomially bounded derivatives by the Gaussian semigroup formula. Conditioning on the finite spin signs preserves that growth. The divergence converges in \(L^2\) and (5) gives the claimed convergence of the signed coefficient.

There is also a precise complementary space for *all* tests invisible to the spins. If a centered \(F(z)\) has \(\mathbb E[F(z)\mid\sigma]=0\), the same conditional Gaussian argument in all site and edge rows gives \(\langle F,A^{-1}F\rangle_\rho\le\|F\|_2^2\). In a finite box the orthogonal complement of this kernel is the span of the posterior observables \(T f(z)=\mathbb E[f(\sigma)\mid z]\), by Hilbert space duality and finite spin dimension. Its pairings with \(B\) have the exact form
\[
 \langle B,Tf\rangle_\rho=\operatorname{Cov}_\mu(Y^2,f)
                         -\mathbb E_\rho D^2(Tf)[g,g].                \tag{10}
\]
The first term follows by averaging \(C^2\) given the spins and canceling its constant Gaussian variance. The second is (1). In the auxiliary example of independent spins, \(B_2\) splits into a sum of one-site even functions by the product Poisson equation, so its centered part lies entirely in the space removed by (9). The full posterior space retains geometric correlations of the interacting spins.

## Signed vertex at a vanishing resolution of the physical readout

There is a resolution where the signed quartic vertex itself retains the leading physical deficit. Observe \(X=Y+\sqrt{\lambda}N\) for independent \(N\sim N(0,1)\). Use the spin law after exhausting the finite free boxes at each fixed \(R\), so \(\operatorname{Var}Y=1\), \(v=\operatorname{Var}X=1+\lambda\), and \(D=-\kappa_4(Y)\). For any fixed \(L<\infty\) allow the entire range \(D^{1/512}\le\lambda\le L\), including \(\lambda=D^{1/512}\to0\). This is a linear readout of the original lift for sufficiently large \(R\) and box. Indeed \(\|c_a\|^2=O(1/\chi_R)<D^{1/512}\) by the susceptibility lower bound and \(D\gtrsim R^{-3}\) from repeated roots. Adding a vector in \(\ker Q^\mathsf T\) orthogonal to \(c_a\) gives a lift \(d\) of \(a\) with \(\|d\|^2=\lambda\). The one-dimensional calculation integrates out the other directions and uses the reversible gradient diffusion of the marginal density. The original path projected onto this readout can have memory. [Repeated-root floor and susceptibility bounds](response-intersection.md)

Write \(p\) for the density of \(X\), \(U_*=-\log p\), and
\[
 \tau(x)=p(x)^{-1}\int_x^\infty y p(y)\,dy,\qquad
 B_*(x)=2\tau(x)-U_*''(x)\tau(x)^2-\tau'(x)^2 .
\]
These are exactly \(g\) and \(B_2\) in the one-dimensional transport for this marginal. Uniformly in the stated range as \(D\to0\),
\[
 \begin{split}
 \operatorname{Var}_p B_*&=\frac{D^2}{2v^2}+O_L(D^{5/2}),\qquad
                    \mathbb E_p|\tau'|^4=O_L(D^4),\\
 \mathbb E_p[U_*^{(4)}\tau^4]&=D+\frac{3D^2}{2v^2}+O_L(D^{5/2}),\\
 \mathbb E_p[(U_*^{(4)})_-\tau^4]&\le C_L
                              \exp[-c_L D^{-1/128}].                  \tag{11}
 \end{split}
\]
In particular the subtracted variance has lower order than the physical deficit at this resolution. The magnitude \(D\) remains an input to (11).

First, for any \(x\), choose the unique real \(t\) with \(x=\lambda t+\mu_tY\), where \(\mu_t\propto e^{tY}\mu\). The posterior law of \(Y\) at \(X=x\) is precisely \(\mu_t\) reweighted by \(\exp[-(Y-\mu_tY)^2/(2\lambda)]\). Every absolute moment about \(\mu_tY\) decreases under this weight, by opposite monotonicity as functions of \(|Y-\mu_tY|\). GHS and spin flip give \(\operatorname{Var}_{\mu_t}Y\le1\) for all real \(t\). Uniform centered Gaussian moment bounds under every \(\mu_t\) follow by integrating the tilted-variance bound along the real field. In particular the posterior has variance at most one and all fixed posterior centered moments are bounded uniformly in \(x,R,\lambda\). Differentiating the log of the Gaussian convolution gives
\[
 \frac{\lambda-1}{\lambda^2}\le
 U_*''(x)=\lambda^{-1}-\lambda^{-2}\operatorname{Var}(Y\mid X=x)
 \le\lambda^{-1},\qquad \|U_*^{(4)}\|_\infty\le C\lambda^{-4}.        \tag{12}
\]
The fourth derivative is minus the posterior fourth cumulant divided by \(\lambda^4\). By the first absolute moment bound, \(U_*'(x)=t+(\mu_tY-\mathbb E[Y\mid X=x])/\lambda\) differs from \(t\) by at most \(1/\lambda\). For \(x\ge0\), \(0\le\mu_tY\le t\) and hence \(x/v\le t\le x/\lambda\). Thus \(U_*'(x)\ge x/(2v)\) when \(x\ge2v/\lambda\). In that tail, integration of \(-p'=U_*'p\) gives \(\tau(x)\le2v\) and \(|\tau'|=|U_*'\tau-x|\le C_L(1+x)(1+\lambda^{-1})\). The law of \(X\) has Gaussian tails with variance proxy \(v\). At a fixed \(\lambda>1\), (12) also yields global strong log-concavity.

For the expansion let \(\phi_v\) be the centered Gaussian density of variance \(v\), and \(H_j\) the probabilists' Hermite polynomials. Put \(T=D^{-1/256}\). On \(|x|\le2T\), for \(0\le j\le4\),
\[
 \left|\partial_x^j
 \left[\frac{p(x)}{\phi_v(x)}-1+\frac{D}{24v^2}H_4(x/\sqrt v)\right]\right|
 \le C_{L,j}D^{3/2}(1+|x|)^{8+j}.                                    \tag{13}
\]
Here the relative estimate on a growing interval is needed for the sign. The zero-field Lee–Yang coefficient bound yields \(\log\mu e^{zY}=z^2/2-Dz^4/24+O(D^{3/2}|z|^6)\) for \(|z|\le cD^{-1/4}\). Fourier-invert the density of \(X\) on the vertical line \(z=x/v+i b\). Finite support of \(Y\) at fixed \(R\) and the Gaussian factor justify the shift. The main exponential is \(e^{vz^2/2-zx}=e^{-x^2/(2v)}e^{-v b^2/2}\). On \(|b|\le D^{-1/16}\), expanding the remaining exponential through its quartic term costs \(C(D^{3/2}|z|^6+D^2|z|^8)\). Beyond this interval the exact integrand divided by \(e^{-x^2/(2v)}\) is bounded by \(e^{-\lambda b^2/2}\), since \(|\mu e^{zY}|\le e^{(\Re z)^2/2}\). Its integrated tail, even after any fixed number of derivatives, is exponentially small since \(\lambda D^{-1/8}\ge D^{1/512-1/8}\). The two retained terms have Gaussian tails as well. Differentiating \(p\) before choosing the shift inserts \((-z)^j\). Differentiating the quotient by \(\phi_v\) gives the indicated polynomial power. The quartic Fourier term is \(-D\,\phi_v^{(4)}/24\). [Lee–Yang coefficients and earlier absolute density expansion](conditional-force.md)

The logarithm of (13) gives \(U_*^{(4)}(x)=D/v^4+O_L(D^{3/2}(1+|x|)^{48})\) for \(|x|\le2T\). Indeed the correction to \(p/\phi_v\) is uniformly \(o(1)\) there, and the first four derivatives of the quadratic and higher remainder in the logarithm satisfy this bound by the product rule. The exponent \(48\) is a loose common upper bound. Since \(48/256<1/2\), the fourth derivative is positive throughout this interval for all sufficiently small \(D\). The actual conditional spin law at each of these observations therefore satisfies \(-\kappa_4(Y\mid X=x)=(1+o(1))\lambda^4 D/v^4\), uniformly. Also \(T\gg2v/\lambda\). Equation (12), the tail bound on \(\tau\), and the Gaussian tail absorb all polynomial powers of \(\lambda^{-1}\) beyond \(T\). This proves the last bound in (11).

On \(|x|\le T\), integration in the formula for \(\tau\) gives
\[
 \begin{split}
 \tau(x)&=v-\frac{D}{6v}H_2(x/\sqrt v)+O_L(D^{3/2}(1+|x|)^K),\\
 \tau'(x)&=-\frac{D x}{3v^2}+O_L(D^{3/2}(1+|x|)^K),\\
 B_*(x)&=v-\frac{D}{2v}H_2(x/\sqrt v)+O_L(D^{3/2}(1+|x|)^K).       \tag{14}
 \end{split}
\]
Here \(K\) is a fixed finite integer. For \(x\ge0\), the integral of \(y\phi_v(y)H_4(y/\sqrt v)\) from \(x\) to infinity is \(v\phi_v(x)(H_4+4H_2)(x/\sqrt v)\). The part beyond \(2T\), including the actual density tail, is exponentially small relative to \(\phi_v(x)\) for \(x\le T\), by the sub-Gaussian tail probability and integration of that tail. A Gaussian tail integral of \(y(1+y)^k\) divided by \(\phi_v(x)\) grows at most polynomially in \(x\). The other two lines follow from \(\tau'=U_*'\tau-x\) and the definition of \(B_*\). Symmetry treats \(x<0\). The error in each line is \(O_{L,q}(D^{3/2})\) in every fixed \(L^q(p)\), using the polynomial bounds from (12) beyond \(T\) and uniformly bounded moments inside. Since \(\mathbb E H_2(X/\sqrt v)=0\) and \(\mathbb E H_2(X/\sqrt v)^2=2-D/v^2\), (14) gives the first line of (11). Applying the exact quartic transport formula to \(p\) gives the signed vertex in its second line. Thus obtaining a scale-independent physical lower bound by this reduction would require an independent lower bound on the coarse quartic coefficient. The controlled microscopic subtraction (4)–(9) and the explicit positive leading sign (11) do not give its absolute magnitude.
