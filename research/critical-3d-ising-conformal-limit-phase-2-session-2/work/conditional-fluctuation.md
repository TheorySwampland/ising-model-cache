# Exact dimer fibers and averaged fluctuation control at criticality

## Status and scope

This note concerns the actual nearest-neighbor, unit-coupling, zero-field Ising model on \(\mathbb Z^3\), at its original \(\beta_c\). No weak-coupling replacement is made. The retained variable is first the magnetization of each disjoint nearest-neighbor pair. This particularly small blocking gives both an exact obstruction and a positive estimate:

* A uniform exponential covariance bound over **every** retained magnetization record is false. A positive-probability finite-volume record leaves an anisotropic critical-or-more-ordered Ising model in the variables being integrated out.
* The original model's Gaussian domination nevertheless gives an averaged fluctuation bound, valid also for the actual infinite-volume conditional projection. It controls the error in smooth field observables without requiring conditional exponential clustering.
* The same argument with a blockwise Neumann flow gives an explicit mesoscopic window for replacing a smooth test by its block average, in every fixed \(L^p\).

These statements do not establish an infrared fixed point, an exponent, a scaling limit, or any of the missing conformal-limit conclusions in `input/problem.md`. The exponent \(\Delta\) below is an arbitrary candidate in the required interval \((1/2,1)\), not a quantity constructed here.

The source snapshot is `TheorySwampland/ising-model-cache@cc607915133250b682262c5385a8052277f363cc`. A narrow search of the supplied Frontier found the previous retained-grid/separator route and its warning about conditional-projection continuity. The present calculation uses pair-magnetization fibers and original-state Gaussian domination; it does not assume that weak convergence of joint laws gives convergence of conditioning on an entire retained record.

## 1. A blocking with an exactly identifiable conditional measure

Write a coarse vertex as \(z=(z_1,z_2,z_3)\), and pair the fine vertices

\[
x_z^-=(2z_1,z_2,z_3),\qquad x_z^+=(2z_1+1,z_2,z_3).
\]

Define

\[
q_z=\frac{\sigma_{x_z^-}+\sigma_{x_z^+}}2,
\qquad
p_z=\frac{\sigma_{x_z^-}-\sigma_{x_z^+}}2. \tag{CF1}
\]

The possible pairs are \((q,p)=(1,0),(-1,0),(0,1),(0,-1)\). Thus \(q_zp_z=0\), \(q_z^2+p_z^2=1\), and the change of variables is bijective. The active set for the integrated variable is

\[
A(q)=\{z:q_z=0\}.
\]

For the exact finite-volume calculation, use a rectangular free box made of whole dimers, or a periodic box whose fine side in direction 1 is divisible by four. Sums below are over bonds present in that box. At a free boundary an absent neighbor contributes zero.

Our normalization is

\[
\mu_\beta(\sigma)\ \propto\
\exp\!\left(\beta\sum_{\{x,y\}:x\sim y}\sigma_x\sigma_y\right),
\]

with each unordered bond counted once. The three types of bonds give

\[
\begin{aligned}
\sigma_{x_z^-}\sigma_{x_z^+}&=2q_z^2-1,\\
\sigma_{x_z^+}\sigma_{x_{z+e_1}^-}
&=q_zq_{z+e_1}-p_zp_{z+e_1}
  +q_zp_{z+e_1}-p_zq_{z+e_1},\\
\sigma_{x_z^-}\sigma_{x_{z+e_j}^-}
+\sigma_{x_z^+}\sigma_{x_{z+e_j}^+}
&=2q_zq_{z+e_j}+2p_zp_{z+e_j},\qquad j=2,3.
\end{aligned} \tag{CF2}
\]

Consequently the full bond sum is

\[
E_q(q)-\sum_{z:z+e_1}p_zp_{z+e_1}
+2\sum_{j=2,3}\sum_{z:z+e_j}p_zp_{z+e_j}
+\sum_z p_z(q_{z-e_1}-q_{z+e_1}), \tag{CF3}
\]

where

\[
E_q(q)=\sum_z(2q_z^2-1)
+\sum_{z:z+e_1}q_zq_{z+e_1}
+2\sum_{j=2,3}\sum_{z:z+e_j}q_zq_{z+e_j}.
\]

The notation \(\sum_{z:z+e_j}\) counts each positively oriented coarse bond once. In particular, no interaction is dropped in this identity.

Set

\[
D_z=(-1)^{z_1},\qquad \tau_z=D_zp_z\quad(z\in A(q)).
\]

The conditional law of \(\tau\), for **every** finite record \(q\), is exactly

\[
\pi^q_\beta(\tau)\ \propto\
\exp\!\left[
\beta\sum_{\substack{z,z+e_1\in A(q)}}\tau_z\tau_{z+e_1}
+2\beta\sum_{j=2,3}\sum_{\substack{z,z+e_j\in A(q)}}\tau_z\tau_{z+e_j}
+\sum_{z\in A(q)}h_z(q)\tau_z
\right], \tag{CF4}
\]

with

\[
h_z(q)=\beta D_z(q_{z-e_1}-q_{z+e_1}).
\]

Thus conditioning on magnetizations produces a ferromagnet on the induced graph of zero-magnetization dimers, with couplings \((\beta,2\beta,2\beta)\) and generally signed fields. Its positivity follows from ferromagnetic pair interactions; FKG association does not require the fields to have one sign. In particular,

\[
D_zD_w\operatorname{Cov}_{\pi^q_\beta}(p_z,p_w)
=\operatorname{Cov}_{\pi^q_\beta}(\tau_z,\tau_w)\ge0. \tag{CF5}
\]

Here and below inactive variables are identically zero. Distinct connected components of \(A(q)\) are conditionally independent, and boundedness of the spins gives the elementary localization bound

\[
\left|\operatorname{Cov}_{\pi^q_\beta}(p_z,p_w)\right|
\le\mathbf1\{z\leftrightarrow w\text{ in }A(q)\}. \tag{CF6}
\]

The exact retained law is therefore

\[
\nu_\beta(q)\ \propto\ e^{\beta E_q(q)}
Z_{A(q)}\bigl(\beta,2\beta,2\beta;h(q)\bigr). \tag{CF7}
\]

This identifies the part of the effective interaction that requires control: the partition function of a possibly large induced anisotropic Ising graph. It is not automatically a small polymer activity.

## 2. A rigorous obstruction to uniform conditional clustering

Take an increasing sequence of free boxes made of dimers and condition on \(q_z=0\) in the whole finite box. This event has positive probability for every box. Equation (CF4) becomes the zero-field anisotropic Ising model on the whole coarse box, with couplings \((\beta,2\beta,2\beta)\).

At \(\beta=\beta_c\), Griffiths monotonicity in the ferromagnetic couplings implies

\[
\langle\tau_0\tau_z\rangle^{\mathrm{free}}_{\Gamma;
(\beta_c,2\beta_c,2\beta_c)}
\ge
\langle\sigma_0\sigma_z\rangle^{\mathrm{free}}_{\Gamma;
(\beta_c,\beta_c,\beta_c)}. \tag{CF8}
\]

Both conditional one-point functions vanish. The absolute conditional \(p\)-covariance is the left side of (CF8). The isotropic critical susceptibility is infinite. One reference is Duminil-Copin–Tassion, Proposition 2.2; critical free/plus equality for this model follows from Aizenman–Duminil-Copin–Sidoravicius. Equivalently, the free-state susceptibility divergence follows from the finite-free correlations used in the proof of that proposition.

It follows that there are no constants \(C<\infty\), \(m>0\), independent of the finite box and retained record, such that

\[
\left|\operatorname{Cov}(p_z,p_w\mid q)\right|
\le C e^{-m|z-w|} \tag{CF9}
\]

for this blocking at the original \(\beta_c\). Otherwise (CF8), followed by the increasing free-volume limit, would make the critical isotropic susceptibility finite.

This proof uses neither a numerical value of \(\beta_c\) nor a strict comparison of critical temperatures. As an optional strengthening, Aizenman–Grimmett, Theorem 2, gives strict monotonicity of the critical temperature in each positive coupling for the finite-range ferromagnetic models at issue. Thus the zero-record model is actually strictly supercritical at the original isotropic \(\beta_c\). The weaker susceptibility argument already proves (CF9) impossible.

The obstruction is specifically to an all-record estimate for this pair-magnetization blocking. It is not a counterexample to the requested critical scaling limit, to every possible block variable, or to an averaged small/large-region construction. It also does not by itself prove non-Gibbsianness of the retained law.

### The bad record has an explicit cost

For any dimer \(\{u,v\}\), condition on all other fine spins. If \(h_u,h_v\) are the external contributions to the two local fields, then \(|h_u|,|h_v|\le5\beta\), and

\[
\mathbb P(q_z=0\mid\sigma_{\{u,v\}^c})
=\frac{e^{-\beta}\cosh(h_u-h_v)}
{e^{\beta}\cosh(h_u+h_v)+e^{-\beta}\cosh(h_u-h_v)}. \tag{CF10}
\]

Consequently

\[
r_-(\beta)\le\mathbb P(q_z=0\mid\sigma_{\{u,v\}^c})
\le r_+(\beta)<1,
\]

where

\[
r_-(\beta)=\frac1{1+e^{2\beta}\cosh(10\beta)},
\qquad
r_+(\beta)=\frac{\cosh(10\beta)}{e^{2\beta}+\cosh(10\beta)}. \tag{CF11}
\]

Successive conditioning is legitimate because different dimers are disjoint. For every finite set \(X\) of dimers,

\[
r_-^{|X|}\le
\mathbb P(q_z=0\text{ for all }z\in X)
\le r_+^{|X|}. \tag{CF12}
\]

In a whole free box of \(N\) dimers there is also the exact identity

\[
\mathbb P(q\equiv0)
=e^{-\beta N}\frac{Z_{\mathrm{anisotropic},\Gamma}}{Z_{\mathrm{fine},\Lambda}}.
\]

In infinite volume the record \(q\equiv0\) has probability zero by (CF12). The obstruction above was deliberately formulated through finite positive-probability records, not by choosing a version of conditioning on this null infinite record. Moreover, the cost of one specified set of zero dimers does not establish summable probabilities for all large connected active sets: their number and their actual geometry remain to be controlled if one uses (CF6).

## 3. A positive original-state estimate from Gaussian domination

The original nearest-neighbor model satisfies a stronger input than a two-point infrared bound. With each edge oriented once, Gaussian domination gives

\[
\mathbb E_\beta\exp\!\left[\sum_e j_e
(\sigma_{\operatorname{tail}(e)}-\sigma_{\operatorname{head}(e)})\right]
\le
\exp\!\left[\frac1{2\beta}\sum_e j_e^2\right]. \tag{CF13}
\]

This is Fröhlich–Simon–Spencer, §2, Theorem 2.1, specialized to scalar Ising spins and the unordered-bond Hamiltonian used here. It holds on periodic boxes. For a finitely supported flow it passes to an infinite-volume periodic limit; at the original three-dimensional \(\beta_c\), uniqueness identifies this limit with the prescribed critical free state. No assertion of Gaussian domination for the conditional fiber measure is being made.

For finitely supported coefficients \(t_z\), put

\[
F_t=\sum_z t_zp_z.
\]

Choose a flow supported only on the disjoint dimer edges, with value \(t_z/2\) oriented from \(x_z^-\) to \(x_z^+\). Then (CF13) yields

\[
\mathbb E e^{sF_t}
\le\exp\!\left[\frac{s^2}{8\beta_c}\sum_z t_z^2\right],
\qquad
\operatorname{Var}(F_t)\le\frac1{4\beta_c}\sum_z t_z^2. \tag{CF14}
\]

If \(\mathcal Q=\sigma(q_z:z\in\mathbb Z^3)\), the Hilbert-space contraction property of conditional expectation gives the actual infinite-state inequality

\[
\boxed{\quad
\mathbb E\operatorname{Var}(F_t\mid\mathcal Q)
\le\frac1{4\beta_c}\sum_z t_z^2.
\quad} \tag{CF15}
\]

This is an averaged conditional bound, not a bound for each record. There is no conflict with Section 2. The same proof works with any conditioning sigma-field in place of \(\mathcal Q\).

For completeness, write \(R_t=F_t-\mathbb E[F_t\mid\mathcal Q]\). Cauchy–Schwarz and conditional Jensen give

\[
\begin{aligned}
\mathbb E e^{sR_t}
&\le
\bigl(\mathbb E e^{2sF_t}\,
\mathbb E e^{-2s\mathbb E[F_t\mid\mathcal Q]}\bigr)^{1/2}\\
&\le
\bigl(\mathbb E e^{2sF_t}\,\mathbb E e^{-2sF_t}\bigr)^{1/2}
\le\exp\!\left[\frac{s^2}{2\beta_c}\sum_z t_z^2\right].
\end{aligned} \tag{CF16}
\]

Thus both the explicit dipole sum and its conditionally centered version have all fixed moment bounds of order \((\sum t_z^2)^{1/2}\). The sharper variance constant in (CF15) comes directly from total variance.

### A finite-torus averaged absolute susceptibility

There is also a stronger statement about absolute conditional covariances in the exact finite system. Use a periodic fine torus with side lengths compatible with the dimer pairing and the staggering \(D_z\), and let \(N\) be its number of dimers. For \(F_D=\sum_zD_zp_z\), (CF5) gives

\[
\mathbb E\operatorname{Var}(F_D\mid q)
=\sum_{z,w}\mathbb E
\left|\operatorname{Cov}(p_z,p_w\mid q)\right|.
\]

Applying (CF14) in finite volume and total variance bounds the right side by \(N/(4\beta)\). Coarse-translation invariance of the original torus law therefore gives, for every coarse vertex \(z\),

\[
\boxed{\quad
\mathbb E\sum_w\left|\operatorname{Cov}(p_z,p_w\mid q)\right|
\le\frac1{4\beta}.
\quad} \tag{CF17}
\]

This holds for every \(\beta>0\) and all such torus sizes, in particular at \(\beta_c\). It proves that a finite averaged susceptibility can coexist with the divergent susceptibility of exceptional fibers.

(CF17) is stated for the exact finite-torus posterior. Passing it to the actual infinite posterior given all \(q\)'s requires an argument identifying that posterior limit; weak convergence of the original finite-volume spin laws alone is not that argument. By contrast, (CF15)–(CF16) hold directly for the infinite-state conditional expectation and do not have this limitation. No uniform spatial tail bound follows just from (CF17).

## 4. Smooth observables do not require fiberwise clustering

For a Schwartz test function \(f\), define

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x.
\]

The exact split is

\[
\begin{aligned}
\Phi_a(f)=c a^{3-\Delta}\sum_z\bigl[
q_z\{f(ax_z^-)+f(ax_z^+)\}
+p_z\{f(ax_z^-)-f(ax_z^+)\}\bigr].
\end{aligned} \tag{CF18}
\]

Let \(Q_a(f)\) denote the first, retained term and \(D_a(f)\) the second. Since \(|p_z|\le1\), lattice summation and the mean value theorem give the deterministic bound

\[
|D_a(f)|\le C_f c\,a^{1-\Delta}. \tag{CF19}
\]

Thus fixed pair blocking preserves every smooth field observable in this deterministic sense whenever \(\Delta<1\), even though some conditional dipole measures have long-range order.

The original-state bound is considerably stronger. With
\(t_z=f(ax_z^-)-f(ax_z^+)\), a Schwartz seminorm controls
\(\sum_z t_z^2\le C_f a^{-1}\), uniformly for \(0<a\le1\). Equations (CF14)–(CF16) imply, for every fixed \(1\le p<\infty\),

\[
\|\Phi_a(f)-Q_a(f)\|_{L^p}
\le C_{p,f,\beta_c,c}\,a^{5/2-\Delta}, \tag{CF20}
\]

and the same order for
\(\|\Phi_a(f)-\mathbb E[\Phi_a(f)\mid\mathcal Q]\|_{L^p}\).
This controls the eliminated contribution as a smooth observable. It does not say that its conditional covariance is uniformly massive, or identify the law of the retained field.

## 5. Mesoscopic blocks: a block-Neumann flow pays the fluctuation error

There is a direct extension to cubic blocks of \(m\) fine sites per side, without iterating the transformed measures. Let \(\mathcal B_m\) partition the fine lattice, and set

\[
f_B=\frac1{|B|}\sum_{x\in B}f(ax),\qquad
r_x=f(ax)-f_B\quad(x\in B).
\]

Then \(\sum_{x\in B}r_x=0\). Retain the block spin sums and define

\[
Q_{a,m}(f)=c a^{3-\Delta}\sum_{B\in\mathcal B_m}
f_B\sum_{x\in B}\sigma_x.
\]

The residual is exactly \(c a^{3-\Delta}\sum_xr_x\sigma_x\). On each block let \(L_B\) be the nearest-neighbor graph Laplacian with only internal edges, that is, the Neumann graph Laplacian. Its inverse on mean-zero functions satisfies

\[
\langle r_B,L_B^+r_B\rangle\le C m^2\|r_B\|_2^2. \tag{CF21}
\]

Indeed, the first nonzero eigenvalue of the path Laplacian is
\(2-2\cos(\pi/m)\), and the cube is its Cartesian product. Solve
\(L_Bu_B=r_B\), and put the gradient flow of \(u_B\) on the internal edges of \(B\), zero on edges joining different blocks. Its divergence is \(r\), and its total energy is

\[
\sum_e j_e^2
=\sum_B\langle r_B,L_B^+r_B\rangle
\le C m^2\sum_xr_x^2
\le C m^4\sum_{\{x,y\}:x\sim y}|f(ax)-f(ay)|^2
\le C_f m^4 a^{-1}. \tag{CF22}
\]

The middle inequality is the same block Poincaré inequality, now applied to the test function. The last inequality follows from a fixed Schwartz derivative seminorm. The statement is immediate first for compactly supported smooth tests; truncation by whole blocks and the same summable seminorm bounds give the Schwartz version.

Applying (CF13) to this flow gives, for every fixed \(p<\infty\),

\[
\boxed{\quad
\|\Phi_a(f)-Q_{a,m}(f)\|_{L^p}
\le C_{p,f,\beta_c,c}\,a^{5/2-\Delta}m^2.
\quad} \tag{CF23}
\]

Conditioning on the sigma-field of all block sums changes only a fixed \(p\)-dependent constant for the corresponding predictor residual, by the argument in (CF16) or contraction in \(L^p\).

Write the physical block side as \(\ell=am\). The bound becomes

\[
\|\Phi_a(f)-Q_{a,m}(f)\|_{L^p}
\le C\ell^2 a^{1/2-\Delta}. \tag{CF24}
\]

It tends to zero when

\[
\ell=o\!\left(a^{(\Delta-1/2)/2}\right).
\]

For \(\ell\asymp a^\theta\), a genuine growing microscopic block and vanishing error are obtained whenever

\[
\frac{\Delta-1/2}{2}<\theta<1. \tag{CF25}
\]

For example, \(\theta=1/3\) works simultaneously for every candidate \(\Delta\in(1/2,1)\), with integer rounding of \(m\) harmless. The elementary bounded-spin estimate would instead give \(C\ell a^{-\Delta}\), requiring \(\theta>\Delta\). The Gaussian-domination flow therefore substantially enlarges the rigorously accessible mesoscopic window.

For fixed positive physical \(\ell\), however, (CF24) does not vanish when \(\Delta>1/2\). The estimate also gives no law for the rescaled block variable \(m^\Delta|B|^{-1}\sum_{x\in B}\sigma_x\). Hence this is not a construction of the critical infrared flow.

## 6. What estimate remains for this route

The all-record exponential-clustering premise is explicitly ruled out for the pair blocking. The replacement premise should be averaged, sensitive to smooth sources, or based on a retained variable that also resolves the exceptional modes.

There is already nontrivial positive control: (CF15), all-moment source control (CF16), and the finite-torus absolute susceptibility bound (CF17). A specific next one-step locality question, stronger than what is proved here, is whether

\[
\lim_{R\to\infty}\ \sup_{L>4R}
\sum_{w:\operatorname{dist}(z,w)>R}
\mathbb E_{\nu_{\beta_c,L}}
\left|\operatorname{Cov}_{\pi^{q}_{\beta_c,L}}(p_z,p_w)\right|
=0. \tag{CF26}
\]

The torus family in (CF26) is restricted to the compatible sizes used above. Equation (CF17) bounds the entire sum uniformly but does not establish this tightness of its spatial tail. In addition, locality of the effective law (CF7) needs control of how its induced-graph partition function responds to changes of the retained record, including changes of its graph, and of the relevant higher connected terms. Those estimates would have to survive subsequent exact integrations at criticality. No such stable norm, contraction, or multiscale induction is supplied by (CF13).

The mesoscopic statement (CF23) can be used now as a rigorous original-observable reduction. What remains is to control the joint laws of the retained variables at growing scales and identify their non-Gaussian critical behavior. Smooth-observable replacement alone neither closes that problem nor implies the full all-real-scale conformal-limit theorem.

## Primary references and exact uses

1. J. Fröhlich, B. Simon, T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking* (1976), [author-hosted PDF](https://math.caltech.edu/SimonPapers/65.pdf). Section 2, Theorems 2.1–2.3; Theorem 2.1 on printed p. 81 supplies the edge-flow exponential bound with coefficient \((2\beta)^{-1}\). All flow constructions and conditional-projection consequences above are derived here.
2. M. Aizenman, H. Duminil-Copin, V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937), [PDF](https://arxiv.org/pdf/1311.1937). Corollaries 1.4–1.5 apply to nearest-neighbor \(\mathbb Z^3\); Appendix B relates vanishing spontaneous magnetization to uniqueness. These identify the critical periodic limit with the prescribed free state. Section 3.3 also records the quadratic infrared-bound formulation.
3. H. Duminil-Copin, V. Tassion, *A New Proof of the Sharpness of the Phase Transition for Bernoulli Percolation and the Ising Model*, [arXiv:1502.03050](https://arxiv.org/abs/1502.03050), [PDF](https://arxiv.org/pdf/1502.03050). Proposition 2.2 and its proof provide critical susceptibility divergence; Section 2.3 records Griffiths monotonicity used in the finite-volume comparison.
4. M. Aizenman, G. Grimmett, *Strict Monotonicity for Critical Points in Percolation and Ferromagnetic Models* (1991), [author-hosted PDF](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf). Theorem 2 supplies only the optional strict-supercriticality strengthening; the main obstruction does not depend on it.

No numerical experiment, fitted exponent, or imported continuum model is used in these conclusions.
