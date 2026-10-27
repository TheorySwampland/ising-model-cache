# Averaged conditional locality: the missing projection-spectrum modulus

## Result and scope

This branch continues CF17/CF26 of `work/conditional-fluctuation.md`, for the actual nearest-neighbor Ising measure and its exact dimer magnetization record. It does not establish CF26. It obtains three more precise conclusions:

1. CF26 is equivalent to uniform continuity at coarse momentum zero of a specific conditional residual spectrum. An explicit finite-torus inequality quantifies this equivalence.
2. The staggered dipole sum is exactly orthogonal to every **linear** retained-magnetization observable. Its nonzero conditional prediction therefore comes from nonlinear record information. This is an actual-model identity, valid at every positive temperature in the finite system.
3. Positivity, the entire unconditional two-point covariance, Gaussian domination, and the resulting uniform susceptibility bound do not by themselves imply the required continuity. Explicit positive-definite covariance sequences satisfy all these covariance constraints and have mass escaping to large distances. They are demonstrations of the insufficiency of those inequalities, not proposed Ising conditional laws or counterexamples to CF26 for Ising.

The parent conformal-limit problem remains unchanged. In particular, no new parameter, fitted exponent, or continuum substitute is introduced.

## 1. Finite system and the exact covariance decomposition

Let the coarse torus be

\[
T_L=(\mathbb Z/L\mathbb Z)^3,\qquad N=L^3,
\]

where \(L\ge4\) is even. The fine torus has side lengths \((2L,L,L)\). Use the zero-field, unit-coupling Ising measure

\[
\mu_{\beta,L}(\sigma)\propto
\exp\left(\beta\sum_{\{x,y\}:x\sim y}\sigma_x\sigma_y\right).
\]

In particular \(\beta\) may be the original infinite-lattice \(\beta_c\). For the dimer variables of CF1, put

\[
D_z=(-1)^{z_1},\qquad \tau_z=D_zp_z,\qquad
m_z(q)=\mathbb E[\tau_z\mid q].
\]

All conditioning in this note is on the **entire finite** dimer record. Define the translation-invariant kernels

\[
\begin{aligned}
K_L(r)&=\mathbb E\operatorname{Cov}(\tau_0,\tau_r\mid q),\\
C_L(r)&=\operatorname{Cov}(\tau_0,\tau_r),\\
M_L(r)&=\operatorname{Cov}(m_0(q),m_r(q)).
\end{aligned} \tag{CL1}
\]

The staggering changes sign under one coarse step in direction 1, but that sign appears twice in every covariance. Thus these are ordinary translation-invariant covariance kernels on \(T_L\).

The conditional gauge-transformed model in CF4 is ferromagnetic, including when its fields have mixed signs. Hence

\[
K_L(r)=\mathbb E\left|\operatorname{Cov}(p_0,p_r\mid q)\right|\ge0.
\]

The kernels \(K_L\), \(C_L\), and \(M_L\) are positive definite, and total covariance gives

\[
C_L=K_L+M_L. \tag{CL2}
\]

Use the Fourier convention

\[
\widehat A_L(k)=\sum_{r\in T_L}A_L(r)e^{-ik\cdot r},
\qquad k\in T_L^*=\frac{2\pi}{L}(\mathbb Z/L\mathbb Z)^3.
\]

Then

\[
0\le\widehat K_L(k)\le\widehat C_L(k),\qquad
\widehat M_L(k)=\widehat C_L(k)-\widehat K_L(k)\ge0. \tag{CL3}
\]

The entrywise positivity additionally implies

\[
0\le\widehat K_L(0)-\widehat K_L(k)
=\sum_rK_L(r)(1-\cos(k\cdot r)). \tag{CL4}
\]

CF17 reads

\[
\widehat K_L(0)=\sum_rK_L(r)\le B_\beta,
\qquad B_\beta=\frac1{4\beta}. \tag{CL5}
\]

Thus the requested absolute covariance tail, on this compatible torus family, is precisely the tail of the nonnegative measure \(K_L(r)\) on the coarse torus.

For another exact formulation, let

\[
T_k=\sum_z e^{ik\cdot z}\tau_z,
\qquad P_LF=\mathbb E[F\mid q].
\]

The operator \(P_L\) commutes with coarse translations, including the scalar sign in the staggered translation representation. Consequently

\[
\begin{aligned}
\widehat C_L(k)&=N^{-1}\|T_k\|_2^2,\\
\widehat M_L(k)&=N^{-1}\|P_LT_k\|_2^2,\\
\widehat K_L(k)&=N^{-1}\|(I-P_L)T_k\|_2^2.
\end{aligned} \tag{CL6}
\]

The estimate needed for locality concerns how the squared norm left by this nonlinear conditional projection varies with momentum. Orthogonality of the projection only bounds that norm separately at each momentum.

## 2. An actual-model identity: the relevant projection is nonlinear

Consider

\[
F=\sum_zD_zp_z=\sum_z\tau_z,
\qquad G=\sum_zD_zq_z.
\]

As fine-spin linear observables their coefficients in direction 1 repeat the patterns
\((1,-1,-1,1)/2\) and \((1,1,-1,-1)/2\), respectively. Translation of the fine spins by one step in direction 1 sends

\[
(F,G)\longmapsto(G,-F).
\]

Fine translation invariance therefore gives

\[
\operatorname{Cov}(F,G)=0,
\qquad \operatorname{Var}(F)=\operatorname{Var}(G). \tag{CL7}
\]

Coarse translation invariance also implies
\(\operatorname{Cov}(F,q_z)=D_z\operatorname{Cov}(F,q_0)\). Summing against \(D_z\) in (CL7) proves

\[
\boxed{\quad
\operatorname{Cov}\left(F,\sum_z a_zq_z\right)=0
\quad\text{for every deterministic }(a_z).
\quad} \tag{CL8}
\]

Thus linear regression on all retained magnetizations removes none of the variance at the momentum controlling (CL5). This does **not** mean \(P_LF=0\). To see this without an asymptotic argument, choose a record with exactly one active vertex \(z\), with \(q_{z-e_1}=1\), \(q_{z+e_1}=-1\), and all remaining \(q\)'s nonzero. This is a positive-probability finite record. CF4 gives a single conditional spin with field \(2\beta D_z\), so

\[
\mathbb E[F\mid q]=\tanh(2\beta D_z)\ne0. \tag{CL9}
\]

In particular \(\widehat M_L(0)>0\) in every finite system, although this argument gives no size-uniform lower bound. Global spin-flip symmetry makes \(P_LF\) odd in \(q\). Equations (CL8)–(CL9) show that its contribution is carried by odd nonlinear functions of the record. Replacing the conditional projection by its linear-regression version loses precisely that information.

## 3. What unconditional infrared control actually supplies

The original nearest-neighbor Gaussian-domination theorem used in CF13 gives

\[
0\le\widehat C_L(k)\le B_\beta
\]

uniformly in \(L,k\), by using flows on the dimer edges. There is a more informative momentum-dependent bound, but it still does not supply the missing continuity.

Let \(S_L(p)\) denote the fine-spin structure factor. Put
\(\theta=(k_1+\pi)/2\). Folding the two fine momenta into a coarse momentum gives the exact identity

\[
\widehat C_L(k)
=\frac14\left[
(1-\cos\theta)S_L(\theta,k_2,k_3)
+(1+\cos\theta)S_L(\theta-\pi,k_2,k_3)
\right]. \tag{CL10}
\]

For a nonzero fine momentum, Gaussian domination bounds its structure factor by
\(1/[\beta\lambda(p)]\), with
\(\lambda(p)=2\sum_{j=1}^3(1-\cos p_j)\). A possible fine zero mode in (CL10) has zero prefactor and contributes nothing. With

\[
s(k)=\sum_{j=2,3}(1-\cos k_j),\qquad
u_\pm(k)=1\pm\sin(k_1/2),
\]

this yields

\[
\widehat C_L(k)\le
B_\beta(k):=\frac1{8\beta}
\left[\frac{u_+(k)}{u_+(k)+s(k)}
+\frac{u_-(k)}{u_-(k)+s(k)}\right]. \tag{CL11}
\]

A vanishing numerator and denominator is assigned contribution zero, corresponding to the absent fine zero mode. Near coarse momentum zero the formula has no such singularity: \(u_\pm\) are near 1, and the upper bound is smooth. Along \((k_1,0,0)\) near zero it is exactly \(1/(4\beta)\).

Being bounded above by this smooth function does not imply continuity of \(\widehat C_L\) or \(\widehat K_L\). Even if uniform continuity of \(\widehat C_L\) near zero were supplied independently, the conditional projection would still need control; see Section 6.

### A useful lower spectral bound from the actual measure

There is also an elementary size-uniform lower bound. Split the fine torus into its two bipartite classes \(E,O\). Conditional on the spins in \(O\), the spins in \(E\) are independent, and their conditional variances are at least

\[
s_\beta:=\operatorname{sech}^2(6\beta).
\]

For any complex fine-spin coefficients \(v\), total variance therefore gives a lower bound \(s_\beta\sum_{x\in E}|v_x|^2\). Conditioning on the other class gives the corresponding odd-site bound. Taking the larger of the two proves the matrix inequality

\[
\operatorname{Cov}(\sigma)\succeq\frac{s_\beta}{2}I.
\]

The map from a coarse coefficient \(t\) to the fine coefficients of \(\sum_zt_z\tau_z\) has squared norm \(\frac12\sum_z|t_z|^2\). Consequently

\[
\boxed{\quad
\widehat C_L(k)\ge d_\beta:=\frac14\operatorname{sech}^2(6\beta)>0
\quad\text{for every }L,k.
\quad} \tag{CL12}
\]

This bound is used below only to make an obstruction to a covariance-based inference fit the **actual** unconditional covariance, instead of an arbitrary covariance envelope.

## 4. Exact equivalence of tail tightness and a Fourier modulus

Write \(|r|_{L,\infty}\) for the sup norm of the representative with coordinates in \([-L/2,L/2]\). Define

\[
\mathcal T_L(R)=\sum_{|r|_{L,\infty}>R}K_L(r),
\qquad
\omega_L(\delta)=
\sup_{\substack{k\in T_L^*\\|k|_\infty\le\delta}}
\{\widehat K_L(0)-\widehat K_L(k)\}. \tag{CL13}
\]

For integers \(R\ge3\), \(L>4R\), one has

\[
\boxed{\quad
\mathcal T_L(R)\le2\omega_L(2\pi/R).
\quad} \tag{CL14}
\]

To prove it, set \(b=\lfloor L/R\rfloor\) and average (CL4) over the frequency box \(k=2\pi n/L\), \(|n_j|\le b\). The average of \(\cos(k\cdot r)\) is

\[
\varphi_{L,b}(r)=
\prod_{j=1}^3\frac1{2b+1}
\sum_{n=-b}^{b}e^{2\pi i nr_j/L}.
\]

It is real and has absolute value at most one. If \(|r|_{L,\infty}>R\), at least one factor is bounded in absolute value by

\[
\frac1{(2b+1)|\sin(\pi r_j/L)|}
\le\frac{L}{2R(2b+1)}\le\frac12.
\]

Thus \(1-\varphi_{L,b}(r)\ge1/2\) on the tail and is nonnegative everywhere. Positivity of \(K_L\) proves (CL14), since the averaged frequencies all satisfy \(|k|_\infty\le2\pi/R\).

Conversely, (CL4) and (CL5) give

\[
\omega_L(\delta)
\le\frac92 B_\beta\delta^2R^2+2\mathcal T_L(R). \tag{CL15}
\]

Indeed, inside the radius-\(R\) box use
\(1-\cos(k\cdot r)\le|k\cdot r|^2/2\le9\delta^2R^2/2\), and outside use the bound two. For each fixed finite collection of small tori, sufficiently small \(\delta\) includes only the zero momentum. Therefore CF26, with the equivalent sup-norm distance, is equivalent to

\[
\lim_{\delta\downarrow0}\sup_{L\text{ even}}\omega_L(\delta)=0. \tag{CL16}
\]

This equivalence identifies a specific missing estimate, rather than merely observing that bounded total mass need not be tight.

## 5. Explicit escaping-mass sequences compatible with the covariance bounds

Fix \(\beta>0\) and choose
\(\lambda=\kappa=d_\beta/4\), with \(d_\beta\) from (CL12). On each coarse torus define the **abstract** kernel

\[
K_L^*(r)=\lambda\mathbf1_{\{r=0\}}+\frac\kappa N. \tag{CL17}
\]

It is entrywise nonnegative and positive definite, with

\[
\widehat K_L^*(k)=\lambda+\kappa\mathbf1_{\{k=0\}},
\qquad \sum_rK_L^*(r)=\lambda+\kappa.
\]

Moreover, for the actual original Ising covariance \(C_L\), (CL12) gives

\[
0\preceq K_L^*\preceq C_L,
\qquad M_L^*:=C_L-K_L^*\succeq(d_\beta/2)I. \tag{CL18}
\]

It follows automatically that this pair satisfies the exact total-covariance decomposition, translation symmetry, positive definiteness of both terms, the actual unconditional two-point upper bounds including (CL11), and the same uniform susceptibility estimate used in CF17. Reversing the fixed staggering also gives the prescribed covariance sign pattern for the un-gauged variables. All entries are bounded, and its diagonal has a strictly positive limit.

Even imposing the actual cross-covariances with every linear retained observable does not exclude this sequence. Set \(s_z=D_zq_z\). The same finite-energy argument gives \(\operatorname{Cov}(\tau,s)\succeq d_\beta I\) as a two-component block covariance, since the pair transformation has squared singular values \(1/2\). Subtracting \(K_L^*\) from its \(\tau\tau\) block alone leaves a positive-definite matrix. Thus the covariance decomposition can preserve all actual linear \(q\) covariances, including (CL8); it is nonlinear conditional-record compatibility that has not been supplied.

Nevertheless, for fixed \(R<L/2\),

\[
\sum_{|r|_{L,\infty}>R}K_L^*(r)
=\kappa\left(1-\frac{(2R+1)^3}{L^3}\right)
\longrightarrow\kappa. \tag{CL19}
\]

The entire mass \(\kappa\) escapes. At the first nonzero momentum \(k_L=(2\pi/L,0,0)\), which tends to zero,

\[
\widehat K_L^*(0)-\widehat K_L^*(k_L)=\kappa.
\]

For every fixed spatial displacement, however,
\(K_L^*(r)\to\lambda\mathbf1_{\{r=0\}}\). Even convergence of every local covariance, including the on-site conditional variance, would therefore not rule out this behavior.

This construction does not assert that \(K_L^*\) is realized by the dimer conditional Ising measure. In particular it does not verify the induced-graph conditional Gibbs specification, its full record dependence, or any nonlinear compatibility constraints. It proves the boundedness/positivity/Fourier argument insufficient: an additional property of the actual conditional projection must be used.

### The same obstruction with a finite-range autocorrelation kernel

The phenomenon is not limited to a single exceptional torus Fourier mode. Take \(L\) divisible by four, \(n=L/4\), and

\[
a_n(u)=n^{-3}\mathbf1_{\{0,\ldots,n-1\}^3}(u),
\qquad \rho_{L,n}(r)=\sum_u a_n(u)a_n(u+r).
\]

Then

\[
\rho_{L,n}(r)\ge0,\qquad
\sum_r\rho_{L,n}(r)=1,\qquad
\rho_{L,n}(0)=n^{-3},\qquad
\widehat\rho_{L,n}(k)=|\widehat a_n(k)|^2\in[0,1].
\]

There is no wraparound in its support when expressed with the shortest representatives: it vanishes if any \(|r_j|\ge n\). Replacing the constant term in (CL17) by \(\kappa\rho_{L,n}\) preserves all the covariance inequalities in (CL18). For every fixed \(R\), the mass inside the radius-\(R\) box is at most \((2R+1)^3/n^3\), so the mass \(\kappa\) again escapes.

Here the spectrum is a nonnegative trigonometric polynomial, a product of squared normalized Dirichlet sums. Its concentration near zero has width of order \(1/n\). At \(k=(2\pi/n,0,0)\), an allowed torus momentum tending to zero, \(\widehat\rho_{L,n}(k)=0\), while \(\widehat\rho_{L,n}(0)=1\). Thus imposing finite range at each finite volume, or smoothness of each individual finite Fourier polynomial, still gives no size-uniform modulus.

## 6. The precise remaining projection estimate

The exact identity behind (CL16) is

\[
\widehat K_L(0)-\widehat K_L(k)
=\bigl[\widehat C_L(0)-\widehat C_L(k)\bigr]
+\bigl[\widehat M_L(k)-\widehat M_L(0)\bigr]. \tag{CL20}
\]

A sufficient route would control, uniformly in the finite volumes, the downward modulus of \(\widehat C_L\) at zero and the **upward** modulus of the posterior-mean spectrum \(\widehat M_L\) there. A bound on their sum in (CL20) would also suffice and could exploit cancellations. Gaussian domination only gives pointwise spectral upper bounds, not these moduli. A smooth upper envelope such as (CL11) does not repair that logical gap.

In the escaping-mass example, \(M_L^*\) has precisely the compensating spectral dip at zero. The positive-definiteness condition \(\widehat M_L^*\ge0\) allows this. More generally, the conditional-expectation projection may remove different fractions of the available spectral norm at neighboring momenta; its being a translation-equivariant orthogonal projection does not force a uniform variation bound.

The actual-model identity (CL8) makes one aspect of this gap particularly sharp: the mode at issue has no linear explanation from the retained field. Any attempt to estimate \(\widehat M_L\) there must account for nonlinear record information. Local finite-window approximation of the conditional expectation in ordinary \(L^2\), without a stronger spatial or spectral norm, is also insufficient by itself: the escaping component in (CL17) is invisible in every limiting local covariance.

Thus this branch supplies a quantitative reformulation of CF26 and a concrete obstruction to paying it by unconditional infrared estimates and positivity alone. A new actual-record estimate is still required, for example a spatially summable control on how the conditional predictor changes under distant record modifications, or a direct uniform bound on the projection-spectrum modulus in (CL20). Neither is asserted here. All statements about the conditional kernels remain in the exact finite-torus scope; no infinite full-record posterior limit is assumed.

## Inputs and provenance

* `work/conditional-fluctuation.md`, CF1–CF17: the exact dimer conditional measure, its fixed covariance sign after staggering, and the original Gaussian-domination bound. The Fourier equivalence, linear-record orthogonality, finite-energy spectral floor, and covariance-data constructions above are derived in this note.
* J. Fröhlich, B. Simon, T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking* (1976), [author-hosted PDF](https://math.caltech.edu/SimonPapers/65.pdf), §2, Theorems 2.1–2.3. This supplies the original nearest-neighbor Gaussian domination used for (CL11); the bond and Laplacian normalizations are displayed above.

No simulation or assumed critical exponent enters this branch. It produces no counterexample to the actual Ising locality claim or to the requested conformal-limit theorem.
