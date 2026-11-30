# A lower bound on quartic transport compensation for every mobility

Author derivation, 2026-11-30. For a finite free nearest-neighbor Ising model, the first-order Langevin transport must carry a prescribed mean flux across each Gaussian site coordinate. Testing its second likelihood derivative on the absolute value of that coordinate gives a variance lower bound with coefficient asymptotic to \((\pi/2)e^{s^2}\) at site strength \(s\). A separate test on bonds covers arbitrarily weak or absent site coordinates. On the strict critical records write \(J_R=\chi_R^2/R^3\). The variance in the uncorrected quartic transport formula is at least \(cJ_R/(1+J_R D_R^\alpha)\), uniformly over every linear Gaussian lift of the physical interaction, every linear guide for the prescribed magnetic source, and every admissible first displacement. Thus along \(J_R\to\infty,\ D_R\to0\), changing the spatial metric or the local reversible mobility still leaves a diverging compensation. A uniformly bounded variance on such growth records would itself imply an original single-layer Binder lower bound.

## The first-order transport for a reversible diffusion

Let \(\mu\) denote the zero-field spin law in a finite free box, let \(Y=a\cdot\sigma\) with \(a\ge0\), and put \(F_i=\mu(Y\sigma_i)\). Use a Gaussian law conditional on the spins, whitened as
\[
 z=Q\sigma+\xi,\qquad \xi\sim N(0,I)\text{ independently of }\sigma,
 \qquad Q^{\mathsf T}Q=B,\quad B_{ij}=\beta\,\mathbf1_{i\sim j}\quad(i\ne j).
\]
The \(z\)-marginal is \(\rho\propto e^{-U}\) with \(U(z)=|z|^2/2-\sum_i\log(2\cosh(Q_{\cdot i}\cdot z))\). Choose any constant \(c\) with \(Q^{\mathsf T}c=a\). Then \(C=c\cdot z=Y+c\cdot\xi\), and \(-\kappa_4(C)=-\kappa_4(Y)=D\). A positive-definite Gaussian prior of any spatial covariance gives this form after whitening. [Original equilibrium lift](lattice-langevin.md)

For a smooth symmetric positive mobility \(M(z)\), the positive stationary operator is \(A_M=\delta_\rho M\nabla\), where \(\delta_\rho v=\nabla U\cdot v-\operatorname{div}v\). Its diffusion has noise \(\sqrt{2M}\) and drift \(\operatorname{div}M-M\nabla U\). The physical Poisson response is \(g=M\nabla A_M^{-1}C\). Equivalently it integrates \(M\nabla e^{-uA_M}C\) over the genuine diffusion ages \(u\) when the inverse is represented by the semigroup. All the estimates below hold for any first displacement with \(\delta_\rho g=C\), including velocities with an added divergence-free field. Use smooth polynomially controlled velocities so that the fourth transport identity exists, or take limits preserving the indicated integrability and integration by parts.

For the straight first displacement \(z\mapsto z+t g(z)\) write
\[
 B_g=2c\cdot g-U''[g,g]-\operatorname{tr}((Dg)^2),\qquad
 W_g=\operatorname{Var}_\rho B_g.
\]
With \(J(g)=\rho[U^{(4)}[g,g,g,g]+6\operatorname{tr}((Dg)^4)]\) the exact identities are
\[
 J(g)-3W_g=D,\qquad
 -\operatorname{Cov}_\rho(B_g,H)
       =\rho[D^2H[g,g]]-\operatorname{Cov}_\rho(C^2,H).                \tag{1}
\]
Indeed \(\delta_\rho^2(g\otimes g)=C^2-B_g\) follows by the product rule using \(\delta_\rho g=C\). The quartic identity follows by the same change of variables as for the Euclidean Poisson solution. The derivatives of its Jacobian are traces of powers of \(Dg\) even for a nonsymmetric Jacobian. Compact cutoffs and Gaussian tails justify differentiation at zero under the stated growth condition. For a constant positive-definite \(M\), \(Dg=M D^2A_M^{-1}C\) is similar to a symmetric matrix. A space-dependent mobility need not have that property, while (1) still fixes the complete signed deterministic term. The bounds concern the first displacement throughout. [Euclidean quartic formula](transport-quartic.md) · [Second-displacement correction and its different optimization problem](optimal-transport.md)

## The flux forced across a single site coordinate

Suppose the lift has independent Gaussian site rows \(x_i=s\sigma_i+\xi_i\), \(s>0\), along with its other rows. The rows may also have different strengths, in which case use \(s=s_i\) separately. Write \(\phi,\Phi\) for the standard normal density and distribution function, and put
\[
 p_s(x)=\frac{\phi(x-s)+\phi(x+s)}2,\qquad
 h_s(x)=\frac{\Phi(x+s)-\Phi(x-s)}{\phi(x-s)+\phi(x+s)}.
\]
Writing \(g_i,c_i\) for components in the site row, all admissible first velocities obey
\[
            \rho[g_i\mid x_i=x]=c_i+F_i h_s(x).                       \tag{2}
\]
For a smooth function \(b(x_i)\), integration by parts gives \(\rho[g_i b'(x_i)]=\rho[C b(x_i)]\). In the joint law the latter is \(c_i\rho[b'(x_i)]+F_i\mu[\sigma_i b(x_i)]\), using \(\mathbb E[Y\mid\sigma_i]=F_i\sigma_i\). Integration of the difference of the two shifted Gaussian densities gives \(\mu[\sigma_i b(x_i)]=\int b'(x)h_s(x)p_s(x)\,dx\). Testing also on bounded antiderivatives of compact smooth functions gives (2) without a flux constant at infinity.

For every smooth even \(f\) of polynomial growth with its relevant derivatives controlled, (1) in fact gives
\[
 -\operatorname{Cov}_\rho(B_g,f(x_i))
     =\rho[f''(x_i)(g_i-c_i)^2].                                     \tag{3}
\]
Given the spins, \(f(x_i)\) has constant conditional mean by evenness. Two conditional Gaussian integrations by parts give \(\operatorname{Cov}(C^2,f(x_i))=c_i^2\,\rho f''+2c_iF_i\mu[\sigma_i f'(x_i)]\). Apply (2) to the last term using \(\mu[\sigma_i f'(x_i)]=\int f''h_s p_s\). This proves (3). In particular all dependence of the forced lower bound on the choice of guide \(c\) disappears. For even convex \(f\), conditional Jensen now gives a bound achieved by the conditional mean on its right,
\[
       -\operatorname{Cov}_\rho(B_g,f(x_i))
           \ge F_i^2 \int f''(x) q_s(x)\,dx,\qquad q_s=p_s h_s^2 .
                                                                         \tag{4}
\]
Even functions of distinct site rows are independent, since their joint conditional law given the spins is a product independent of the signs. Orthogonal projection and (4) imply
\[
 W_g\ge \sum_i F_i^4\,\mathcal K(s_i),\qquad
 \mathcal K(s)=\sup_{f\ {\rm even,\ convex}}
          \frac{(\int q_s\,df'')^2}{\operatorname{Var}_{p_s}f}.        \tag{5}
\]
Here \(df''\) denotes the nonnegative distributional second derivative and the supremum may be taken over smooth convex tests of polynomial growth with nonzero variance. For instance the hinge \(f(x)=|x|\) is allowed by approximation with smooth convex functions and passage in (4). The simpler quadratic amplitude projection for the original Euclidean solution also follows from (3). [Earlier quadratic site-amplitude projection (3)–(4)](transport-correction.md)

In particular
\[
 \mathcal K(s)\ \ge\
 \frac{[2q_s(0)]^2}{\operatorname{Var}|N(s,1)|},\qquad
     2q_s(0)=\frac{(2\Phi(s)-1)^2}{2\phi(s)},\qquad
 \boxed{\displaystyle\mathcal K(s)=(\pi/2+o(1))e^{s^2}\quad(s\to\infty).}       \tag{6}
\]
The last constant is sharp for the full class of single-site even convex witnesses in (5). Here is the upper bound. Let \(X=|N(s,1)|\), \(m_s=\operatorname{Var}X\to1\), and \(K_s(y)=\operatorname{Cov}(X,(X-y)_+)\). Every even convex test, up to an additive constant, is a positive mixture of \((|x|-y)_+\) for \(y\ge0\), including \(y=0\). The numerator's square root on such a hinge is \(2q_s(y)\). Uniformly for \(y\le s/2\), \(K_s(y)=m_s+o(1)\), since \((y-X)_+\) has exponentially small \(L^2\) norm. Also
\[
 \frac{q_s(y)}{q_s(0)}\le(1+o(1))\,\frac{e^{y^2/2}}{\cosh(sy)}
         \le 1+o(1)
\]
there. The last logarithm is decreasing on this interval for \(s\) large, as \(s\tanh(sy)\ge y\). For \(s/2\le y\le s+1\), \(q_s(y)\le C e^{s^2/8}\) and \(K_s(y)\ge c\). The latter follows from the covariance formula with two independent copies, keeping one in \([s-1,s-1/2]\) and one in \([s+2,s+3]\). For \(y\ge s+1\), putting \(d=y-s\), Gaussian tail integration gives \(q_s(y)\le C\phi(d)/(1+d)^2\). The same covariance formula keeping the lower copy at \(X\le s\) yields \(K_s(y)\ge c\,\mathbb E[(X-y)_+]\ge c'\phi(d)/(1+d)^2\). For the last inequality integrate the \(N(s,1)\) density between \(y+(1+d)^{-1}\) and \(y+2(1+d)^{-1}\). Altogether
\[
 2q_s(y)\le(1+o(1))\,2q_s(0)\,K_s(y)/m_s
\]
uniformly on \(y\ge0\). Integrate against the positive mixture and apply Cauchy–Schwarz to \(\operatorname{Cov}(X,f(X))\). This gives the upper bound matching the single hinge in (6). No attainability over full coupled-lattice velocities is needed for this calculation.

The same forced flux can be read on the actual stationary trajectory. If \(M(z)\preceq L I\) and the site strengths equal \(s\), the unnormalized autocorrelation has the lower bound
\[
 \int_0^\infty \rho[C e^{-uA_M}C]\,du
     =\rho[g^{\mathsf T}M^{-1}g]
     \ge L^{-1}\operatorname{Var}_{p_s}(h_s)\sum_i F_i^2,\qquad
 \operatorname{Var}_{p_s}(h_s)\sim
          \frac{\pi\sqrt{2\pi}}{4s}e^{s^2/2}.                         \tag{6a}
\]
The energy identity is for the actual Poisson velocity, with the usual finite-energy convention. By (2), each row variance is at least \(F_i^2\operatorname{Var}_{p_s}(h_s)\). Also \(\int h_s p_s=s\) by testing on \(b(x)=x\), and \(\int h_s^2p_s=\int q_s\). On \(|x|\le s/2\), change variables \(y=sx\) in the explicit \(q_s\). After removing \(\sqrt{2\pi}e^{s^2/2}/(4s)\), the integrand tends to \(\operatorname{sech}y\) and is bounded by \(2e^{-3|y|/4}\). Its integral tends to \(\pi\). The remaining regions contribute \(O(se^{s^2/8}+1)\) by the tail bounds for \(q_s\) above. This proves (6a). The mobility factor \(L^{-1}\) keeps track of the rate units. The variance obstruction (5) has no such factor.

## The bond witness when private site noise is small

At finite volume there is a canonical representation for every Gaussian matrix \(Q\) that preserves the physical nearest-neighbor action. On a connected free box let \(S\) be the diagonal parity sign. The matrix \(S B S=\operatorname{diag}(B_{ii})-\beta\,\mathrm{Adj}\) is positive semidefinite. Its lowest eigenvalue \(\lambda\ge0\) has a strictly positive eigenvector \(v\), by Perron–Frobenius applied to a large scalar minus this matrix. Use site strength \(s=\sqrt\lambda\), and give every edge \(e=ij\) an independent Gaussian row
\[
 z_e=b_{ei}\sigma_i+b_{ej}\sigma_j+\xi_e,\qquad
 b_{ei}=\sqrt{\beta v_j/v_i},\qquad b_{ej}=\sqrt{\beta v_i/v_j}.
                                                                    \tag{7}
\]
The off-diagonal Gram entries are \(\beta\), and the eigenvector relation gives \(\lambda+\sum_{e\ni i} b_{ei}^2=B_{ii}\). The canonical and the actual \(Q\) thus have the identical Gram matrix. After padding either with independent, unused Gaussian coordinates, an orthogonal map identifies their columns and all lifted laws. Under padding take \(g'=(g,0)\), \(c'=(c,0)\), then rotate both. The scalar \(B_g\), its variance, and the divergence equation are preserved. Thus (7) provides a test even for an initial nonlocal Gaussian square root or a fully mixed spatial metric. When \(\lambda=0\) the analysis applies to sources admitting a linear guide, and the uniform inequalities also apply on approaching a singular lift with positive \(\lambda\).

For any fixed Gaussian direction \(d\), put \(Z=d\cdot z\), \(w=Q^{\mathsf T}d\). In (1) use \(H=Z^2\) and \(\rho[d\cdot g]=\rho[CZ]\). The joint Gaussian noise has zero fourth cumulant, so
\[
  -\operatorname{Cov}_\rho(B_g,Z^2)
    =-\kappa_\mu(Y,Y,w\cdot\sigma,w\cdot\sigma)
                         +2\operatorname{Var}_\rho(d\cdot g).         \tag{8}
\]
For the edge test \(Z=z_e\), the mixed physical term is at least \(2b_{ei}^2 F_i^2+2b_{ej}^2 F_j^2\), since the diagonal entries of the fourth-deficit matrix are \(2F_i^2\), its off-diagonal entries are nonnegative, and \(b_{ei}b_{ej}=\beta>0\). These signs and diagonal identities hold also for coincident source marks. [Original equal-time deficit matrix](source-geometry.md)

For any set \(\mathcal B\) of edges test on \(H_{\mathcal B}=\sum_{e\in\mathcal B}z_e^2\). Given the spins the rows are independent Gaussians, and the only nonconstant term in the conditional mean is \(2\beta\,\mathcal E_{\mathcal B}\), where \(\mathcal E_{\mathcal B}=\sum_{ij\in\mathcal B}\sigma_i\sigma_j\). Write \(T_{\mathcal B}=\sum_{e=ij\in\mathcal B}(b_{ei}^2+b_{ej}^2)\ge2\beta|\mathcal B|\). The conditional variance formula for a unit-variance Gaussian square yields
\[
 \operatorname{Var}(H_{\mathcal B})
 \le 2|\mathcal B|+8T_{\mathcal B}
                   +4\beta^2\operatorname{Var}_\mu\mathcal E_{\mathcal B}.
\]
Hence the fully finite, stationary variance test is
\[
 W_g\ge
 \frac{4[\sum_{e=ij\in\mathcal B}(b_{ei}^2F_i^2+b_{ej}^2F_j^2)]^2}
 {2|\mathcal B|+8T_{\mathcal B}+4\beta^2\operatorname{Var}_\mu\mathcal E_{\mathcal B}}.
                                                                    \tag{9}
\]
Unbalanced endpoint amplitudes also satisfy this inequality. Only the physical bond-energy variance can add a collective cost to the denominator.

## The original single-layer consequence

Use the fixed nonnegative magnetic probe of the problem, with its infinite-volume variance normalization on each finite box. Choose all edges in a cube inside a positive plateau of the probe. There are \(\asymp R^3\) such edges, and \(F_i\ge c_\varphi\sqrt{\chi_R/R^3}\) throughout its endpoints in all sufficiently large outer boxes at fixed \(R\). This is a two-point plateau estimate and holds without an assumption on \(D_R\). On strict axial records take \(p'<3/2\) as in the native bond-energy bound and set
\[
     J_R=\chi_R^2/R^3,\qquad \alpha=\frac{3-2p'}{2(3-p')}>0.
\]
The existing single-replica result gives \(\operatorname{Var}_\mu\mathcal E_{\mathcal B}\le C R^3J_R D_R^\alpha\) in the infinite free state. If that result is applied to a fixed enclosing box of edges, GKS bounds the smaller variance by the enclosing one. At fixed \(R\) the bond variance converges under exhaustion since the observable is finite. Writing \(t_{\mathcal B}=T_{\mathcal B}/|\mathcal B|\ge2\beta\), (9) gives a constant times \(J_R t_{\mathcal B}^2/(1+t_{\mathcal B}+J_R D_R^\alpha)\) after exhaustion, with lower bound uniform in every choice of lift and mobility. The same uniformity holds if these choices vary with the enclosing finite box. In particular
\[
 \boxed{\displaystyle
 \liminf_{\Lambda\uparrow\mathbb Z^3}\ \inf_{Q,c,g} W_g
       \ \ge\ \frac{c_\varphi J_R}{1+C_\varphi J_R D_R^\alpha}.}    \tag{10}
\]
Use only admissible choices with the quartic identity in (1) and the correct physical pair couplings. For fixed private site strength \(s>0\), (5) further gives \(W_g\ge c_\varphi\mathcal K(s)J_R\) from the same plateau. A pure OU direction added to a guide leaves both lower bounds in force. [Physical plateau](transport-quartic.md) · [Original bond-energy bound (6) and strict-record hypotheses](dynamic-wick-square.md)

Thus if \(W_g\) stays bounded by \(W_0\) after exhausting a sequence of strict growth records, rearrangement of (10) gives \(D_R\ge c(1+W_0)^{-1/\alpha}\) there for \(R\) sufficiently large. This is a sufficient criterion for the prescribed non-Gaussian subsequence in the original equal-time model. Conversely, under \(D_R\to0,\ J_R\to\infty\), every first-order choice has diverging \(W_g\). The share \(D/J(g)=1-3W_g/J(g)\) is at most \(C D_R[J_R^{-1}+D_R^\alpha]\) in the box limsup, uniformly in those choices. With fixed site strength it is at most \(C D_R/[\mathcal K(s)J_R]\) even without the strict-record energy estimate. The actual size of \(D_R\) remains open. A second-order displacement changes \(B_g\) itself and is outside the first-order obstruction. [Field criterion](../input/problem.md) · [Optimized second displacement](optimal-transport.md)
