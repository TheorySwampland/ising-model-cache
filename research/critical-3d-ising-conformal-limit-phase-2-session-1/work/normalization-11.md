# Local composite fields, thermal experiments, and the hidden white-noise sector

Date: 2026-10-28 (America/Los_Angeles). Thirteenth exploration batch, continuing main `0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f`. The complete unit ENTRY and both input documents were read. This is an author-level derivation, not an independent review or a historical priority claim.

## 1. What changes beyond the spin-only field transfer

The preceding [normalization-10.md](normalization-10.md), PM2--PM19, proves a mass gap on the actual point-deleted graph
\[
Q_m=(m\mathbb Z)^3,\qquad H_m=\mathbb Z^3\setminus Q_m,
\qquad m\ge2.
\]
Its public arbitrary-real-field DSS input controls the conditional **spin** covariance at every record. [symmetry-11.md](symmetry-11.md) used this to approximate the original spin field by one local point-supported field. Neither result directly asserts concentration for an arbitrary nonlinear local observable under its own tilt.

This note pays that distinction. A monotone-coupling exposure argument gives a conditional bounded-difference inequality for **every** local function of the hidden spins. Consequently one actual sparse record simultaneously carries any fixed finite collection of bounded local spin observables, with their original pure-power normalizations, whenever their proposed dimensions are below \(3/2\). This includes bond energies and anisotropic bond combinations. No energy exponent or energy-field limit is asserted to exist.

There is a geometric issue absent in the earlier \(\Delta<1\) spin construction. Moving each cell's mass to one corner costs \(mR^{\Delta-1}\), which does not vanish for energy-sized dimensions \(1\le\Delta<3/2\). A positive barycentric deposition on the eight cell corners cancels that first-order displacement and changes the cost to \(m^2R^{\Delta-2}\). No derivatives of delta masses or profile-dependent field maps are needed.

At the boundary normalization \(R^{-3/2}\), the centered hidden field does not disappear. For each fixed spacing it converges conditionally to Gaussian white noise, independently of arbitrary bounded observables of the actual record. This identifies the local fluctuation sector removed by the conditional predictor; it does not make the critical retained field Gaussian.

The quantitative companion [interface-boundary-05.md](interface-boundary-05.md) additionally supplies a massive interval above the original \(\beta_c\). It permits a separate Fisher-information theorem for actual joint magnetic and thermal perturbations. That theorem is restricted to the stated ferromagnetic coupling interval. The generic local-observable entropy theorem below does not need the tilted law to remain ferromagnetic and makes no such Fisher claim.

## 2. An elementary FKG covariance domination

This is the discrete coordinate-oscillation version of the association argument already recorded in session-2 [association-clustering.md, AC6](https://github.com/TheorySwampland/ising-model-cache/blob/9445dbf4a3770ca71967905a4138dee24d1b91f6/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/association-clustering.md). Its complete proof was read at concurrent main `9445dbf4a3770ca71967905a4138dee24d1b91f6`, blob `5dd869388d4254722d29bf5c60b93a1af82d9410`. It is an inherited elementary mechanism, recalled to specify the constants and its nonlinear hidden-model use.

For a function \(F\) of finitely many binary spins, define
\[
\ell_i(F)=\frac12\sup_{\sigma_{\ne i}}
 |F(\sigma_{\ne i},+)-F(\sigma_{\ne i},-)|.
\tag{LC1}
\]
If \(\mu\) is positively associated, put \(A_F=\sum_i\ell_i(F)\sigma_i\). Both \(A_F+F\) and \(A_F-F\) are increasing. Apply association to their two sign choices and the analogous choices for \(G\). Adding the same-sign inequalities, and then the opposite-sign inequalities, gives
\[
\boxed{
|\operatorname{Cov}_\mu(F,G)|
\le\sum_{i,j}\ell_i(F)\ell_j(G)
          \operatorname{Cov}_\mu(\sigma_i,\sigma_j).
}
\tag{LC2}
\]
The supports may overlap. The argument uses association, not a sign assertion about the derivatives of \(F\) or \(G\).

Every conditional hidden pair-Ising model is associated, even with mixed-sign boundary fields. Thus DSS followed by Schur gives
\[
\operatorname{Var}_{\kappa_m^\eta}F
\le\chi_m\sum_{i\in H_m}\ell_i(F)^2,
\qquad
\chi_m=\sup_{x\in H_m}\sum_yG_m(x,y).
\tag{LC3}
\]
This is a variance inequality in the given pair law. Exponentially tilting by a general \(F\) need not preserve that law class, so (LC3) is not differentiated or integrated through such a tilt.

For later use, (LC2) also proves mixing of the original critical free state without an additional ergodicity premise. Its original infrared bound \(G(x,y)\le C/(1+|x-y|)\) makes the covariance of any two bounded cylinder functions tend to zero as their supports separate. The state, and each point-record factor under \(m\mathbb Z^3\) translations, is therefore mixing and ergodic. This use of the original infrared input has the same scope as SP and SF; no infrared multiplier is assigned to the diluted graph.

## 3. Conditional concentration without a nonlinear-tilt covariance assumption

First work on a finite hidden vertex set \(V\). Allow arbitrary real fields, retain the actual fixed record, and suppose the nonnegative pair couplings satisfy \(k_{ij}\le b\). Assume their free zero-field covariance is bounded by a symmetric kernel \(G_*\) with row sums at most \(\chi_*\). The original PM model uses \(b=\beta_c\), \(G_*=G_m\).

Expose the hidden spins in any order. For the Doob martingale of \(F\), condition on the past and compare the two possible values of the next spin at \(i\). The remaining two pair models are monotonically coupled. Changing \(\sigma_i\) from minus to plus changes the field at each unexposed neighbor \(u\) by \(2k_{iu}\). Field interpolation and DSS give
\[
\Pr(\sigma_j^+\ne\sigma_j^-)
\le\sum_{u\sim i}k_{iu}G_*(u,j)
\quad(j\ne i).
\tag{LC4}
\]
Removing exposed vertices only reduces the zero-field comparison covariance. Its bound is uniform in the values of the past and in all original fields. The possible martingale increment has range length at most
\[
2B_i,
\qquad
B_i=\ell_i(F)+\sum_{u,j}k_{iu}G_*(u,j)\ell_j(F).
\tag{LC5}
\]
Indeed a change in \(F\) along a coupled pair is at most twice the sum of its coordinate oscillations over disagreements; average this bound in the monotone coupling.

Conditional Hoeffding, successively along the exposure, gives
\[
\log E\exp\{t(F-EF)\}
\le\frac{t^2}{2}\sum_i B_i^2
\le\frac{t^2}{2}(1+6b\chi_*)^2
                      \sum_i\ell_i(F)^2.
\tag{LC6}
\]
The last inequality uses the operator norms of the degree-six coupling matrix and of \(G_*\). It does not require \(6b\chi_*<1\). Finite-volume convergence and source truncation extend this to bounded summable observables in the unique infinite hidden kernel. Define
\[
K_m=1+6\beta_c\chi_m.
\]
Then, for every actual record and every real \(t\),
\[
\boxed{
E\left[e^{t(F-E[F\mid\mathcal Q_m])}\mid\eta\right]
\le\exp\left\{\frac{t^2K_m^2}{2}
                  \sum_{i\in H_m}\ell_i(F)^2\right\}.
}
\tag{LC7}
\]
For a linear spin source PM gives the smaller constant \(\chi_m\); (LC7) is used for its larger class of nonlinear observables. It is a new payment of that hypothesis, not a replacement of PM's sharper magnetic estimate.

## 4. Arbitrary bounded local observable families

Let \(\tau^\alpha\), \(1\le\alpha\le s\), be fixed bounded real functions supported on finite sets \(S_\alpha\), and write \(\tau_x^\alpha\) for their translates. Subtract their original expectations if a centered field is desired. Put
\[
L_\alpha=\sum_{u\in S_\alpha}\ell_u(\tau^\alpha),
\qquad
F_\alpha=\sum_x a_{\alpha,x}\tau_x^\alpha,
\quad a_\alpha\in\ell^1\cap\ell^2.
\tag{LC8}
\]
Young's convolution inequality bounds the squared coordinate-oscillation sum of \(F_\alpha\) by \(L_\alpha^2\|a_\alpha\|_2^2\). For a vector direction \(v\), Cauchy--Schwarz over \(\alpha\) therefore yields
\[
\sum_i\ell_i(v\cdot F)^2
\le |v|^2\sum_\alpha L_\alpha^2\|a_\alpha\|_2^2.
\]
Writing \(M=E[F\mid\mathcal Q_m]\), the conditional vector bound is
\[
\boxed{
E[e^{v\cdot(F-M)}\mid\eta]
\le e^{D|v|^2/2},
\qquad
D=K_m^2\sum_\alpha L_\alpha^2\|a_\alpha\|_2^2.
}
\tag{LC9}
\]
The observables may be even, odd, or of neither parity. In particular \(\tau_x=\sigma_x\sigma_{x+e_i}\) has \(L=2\). A nontrivial local observable with zero \(L\) is constant and has no residual.

### 4.1 Actual experiments for these nonlinear observables

Let \(\mu_\theta\propto e^{\theta\cdot F}\mu_0\), with actual record marginal \(\nu_\theta\), conditional kernel \(K_\theta\), and bare predictor family \(\bar\nu_\theta\propto e^{\theta\cdot M}\nu_0\). Equation (LC9) gives the exact source decomposition
\[
\log E[e^{\theta\cdot F}\mid\eta]
=\theta\cdot M(\eta)+W_\theta(\eta),
\qquad 0\le W_\theta\le A_\theta:=D|\theta|^2/2.
\tag{LC10}
\]
The record density identity RF34 and the bounded-range entropy lemma RF35 in [retained-response-11.md](retained-response-11.md) apply verbatim. Hence
\[
D(\nu_\theta\Vert\bar\nu_\theta),\quad
D(\bar\nu_\theta\Vert\nu_\theta)
\le D^2|\theta|^4/32.
\tag{LC11}
\]
For the conditional kernels, reverse entropy is exactly \(W_\theta\). For forward entropy, apply convexity to
\(q(t)=\log E[e^{t\theta\cdot(F-M)}\mid\eta]\).
Since \(0\le q(t)\le D|\theta|^2t^2/2\),
\(q'(1)-q(1)\le q(2)-2q(1)\le2D|\theta|^2\).
Consequently
\[
\begin{split}
D(\nu_\theta K_0\Vert\mu_\theta)&\le D|\theta|^2/2,\\
D(\mu_\theta\Vert\nu_\theta K_0)&\le2D|\theta|^2,\\
\|\mu_\theta-\nu_\theta K_0\|_{\rm TV}
&\le\sqrt D\,|\theta|/2.
\end{split}
\tag{LC12}
\]
The TV estimate uses the reverse entropy and the symmetry of TV. The decoder is still the original zero-source hidden pair kernel, independent of \(\theta\). A local finite-window decoder adds precisely the PM/QL boundary-tail term, as in RF49. These statements hold for every real \(\theta\), including when the source-tilted model has multispin interactions or negative effective pair couplings. Only the base conditional model was used for (LC7).

No all-parameter covariance or Fisher ceiling is inferred from (LC10). A bounded sub-Gaussian log-moment function does not by itself bound every one of its tilted second derivatives.

## 5. One simultaneous local field below dimension three halves

Choose fixed dimensions \(0\le\Delta_\alpha<3/2\), amplitudes \(c_\alpha\), and centered local observables \(\tau^\alpha\). Define
\[
\Phi_R^\alpha
=c_\alpha R^{\Delta_\alpha-3}
       \sum_x\tau_x^\alpha\delta_{x/R},
\qquad
\Xi_{R,m}^\alpha=E[\Phi_R^\alpha\mid\mathcal Q_m].
\tag{LC13}
\]
There is no variance normalization. Work in a finite direct sum of the weighted Hilbert spaces used in SF, now with
\[
q>7/2,\qquad \rho>3,
\qquad \|T\|_{q,\rho}=\|\langle u\rangle^{-\rho}T\|_{H^{-q}}.
\tag{LC14}
\]
For any Hilbert test vector, apply (LC7) and the local convolution estimate preceding (LC9). This gives a positive trace-class Gaussian proxy for \(\Phi_R-\Xi_{R,m}\), with trace at most
\[
d_{R,m}\le C_{\tau,c,q,\rho}
 K_m^2\sum_\alpha R^{2\Delta_\alpha-3}.
\tag{LC15}
\]
For a finite family one may use Cauchy--Schwarz to dominate cross-operator terms by a block-diagonal proxy; the fixed family size is absorbed in \(C\). The Gaussian-randomization argument SF11--SF14 then gives, for every record,
\[
E\left[\exp\left\{
\frac{\|\Phi_R-\Xi_{R,m}\|_{q,\rho}^2}{4d_{R,m}}
\right\}\middle|\eta\right]\le e^{1/2}.
\tag{LC16}
\]
Here and below the norm is the Hilbert direct-sum norm. If \(d_{R,m}=0\), the residual is zero and no division is needed. This step reuses the earlier trace argument; the new input is its payment for every fixed local composite, not only a spin.

### 5.1 Local means and second-order deposition

Let \(k_x^{\alpha,[r]}(\eta)\) be the expectation of \(\tau_x^\alpha\) in the actual finite hidden ball containing its support with a hidden buffer of radius \(r\). It uses the observed point spins incident to that ball and a fixed free hidden boundary convention. Monotone coupling and the hidden exponential covariance tail give
\[
\sup_{x,\eta}
|k_x^{\alpha,[r]}(\eta)-E[\tau_x^\alpha\mid\eta]|
\le C_\alpha C_m e^{-r/(2\xi_m)}
=:C_\alpha\epsilon_m(r).
\tag{LC17}
\]
Subtract the same original expectation when \(\tau\) is centered. The estimate uses a finite-vector coupling, not monotonicity of \(\tau\).

For \(z\in Q_m\), define the tensor-product tent weights
\[
\lambda_z(x)=\prod_{i=1}^3
\left(1-\frac{|x_i-z_i|}{m}\right)_+.
\]
They obey
\[
\lambda_z(x)\ge0,\quad
\sum_z\lambda_z(x)=1,\quad
\sum_z\lambda_z(x)z=x,\quad
\lambda_z(x)=0\ \text{if }|z-x|_\infty>m.
\tag{LC18}
\]
At most eight terms are nonzero. Define one point-supported field for each local operator, simultaneously and independently of all test functions:
\[
\boxed{
\Psi_{R,m,r}^\alpha
=c_\alpha R^{\Delta_\alpha-3}
\sum_{z\in Q_m}
\left(\sum_x\lambda_z(x)k_x^{\alpha,[r]}(\eta)\right)
\delta_{z/R}.
}
\tag{LC19}
\]
Its coefficient at \(z\) depends only on the actual record within radius \(r+3m+C_\tau\). Its support is the same sparse point set for the whole operator family.

To estimate the displacement, represent an atom in \(H_{q,\rho}\) by
\(v(u)=\langle u\rangle^{-\rho}(1-\Delta_{\rm Lap})^{-q/2}\delta_u\)
in \(L^2\). For \(q>7/2\), this map has two Hilbert derivatives, each bounded by a constant times \(\langle u\rangle^{-\rho}\). Taylor's formula and the first-moment identity in (LC18) give, when \(m/R\le1\),
\[
\left\|\delta_{x/R}-\sum_z\lambda_z(x)\delta_{z/R}
\right\|_{q,\rho}
\le C(m/R)^2\langle x/R\rangle^{-\rho}.
\tag{LC20}
\]
Summing the bounded coefficients, and using (LC16)--(LC17), proves for every finite \(p>0\)
\[
\boxed{
\left\|\|\Phi_R-\Psi_{R,m,r}\|_{q,\rho}\right\|_{L^p}
\le C_p\left[
K_m\left(\sum_\alpha R^{2\Delta_\alpha-3}\right)^{1/2}
 +\sum_\alpha R^{\Delta_\alpha}\epsilon_m(r)
 +m^2\sum_\alpha R^{\Delta_\alpha-2}
\right].
}
\tag{LC21}
\]
For \(p<1\), combine the finite number of terms using the usual quasi-norm inequality; its fixed factor is included in \(C_p\).

The qualitative PM theorem already permits a deterministic nested slow diagonal making all terms tend to zero. The quantitative companion gives constants \(E_m\le C e^{Cm}\) controlling \(K_m\), the covariance tail and its length. Let \(\Delta_* =\max_\alpha\Delta_\alpha<3/2\). Choose
\[
0<\eta<\min\{3/2-\Delta_*,1\},
\qquad
m(R)\asymp\theta\log(2+R),
\quad E_{m(R)}\le R^\eta,
\tag{LC22}
\]
with sufficiently small \(\theta>0\), using the dyadic staircase to retain nested point sets. Choose
\(r(R)=C E_{m(R)}[\log(2+R)+\log(2+E_{m(R)})]\)
with a large enough fixed constant. Then \(r/R\to0\), the first term of (LC21) is \(O(R^{\eta+\Delta_*-3/2})\), the localization error is arbitrarily polynomially small, and the last term is \(O(\log^2R\,R^{\Delta_*-2})\). Thus
\[
\|\Phi_R-\Psi_R\|_{L^p(H_{q,\rho})}\longrightarrow0
\quad\text{for every finite }p>0.
\tag{LC23}
\]
This is a simultaneous field-level statement about actual local operators below dimension \(3/2\), with original amplitudes, explicit logarithmic dilution and vanishing physical dependence range. As in SF, it transfers the complete joint-law limit question. It does not prove tightness or moment convergence of an individual composite field: the original uniform moment bounds needed for that additional conclusion must still be supplied. The special spin-family moment transfer in SF remains available with its already paid Ising inputs.

## 6. The central-limit boundary is a conditional white-noise sector

Session-2 [checkerboard-noise.md, CB17--CB22](https://github.com/TheorySwampland/ising-model-cache/blob/9445dbf4a3770ca71967905a4138dee24d1b91f6/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md) already identifies an independent ultraviolet white noise for the conditionally independent checkerboard spins. That complete note was read at `9445dbf4a3770ca71967905a4138dee24d1b91f6`, blob `00eab15265aeb2b34fc650e7377b71e7638e280f`. The result below extends that mechanism to a connected, interacting massive hidden graph, and to any fixed finite family of bounded local observables. Its proof replaces the conditional product calculation by uniform conditional cumulant summability. The basic white-noise separation is not being claimed as a first discovery of this batch.

This section fixes \(m\); it does not assert a uniform quenched central limit theorem for arbitrary growing spacings. For the same finite collection of local observables, define
\[
Z_R^\alpha(f)=R^{-3/2}\sum_x f(x/R)
\bigl(\tau_x^\alpha-E[\tau_x^\alpha\mid\mathcal Q_m]\bigr).
\tag{LC24}
\]
The limiting covariance matrix is
\[
\Gamma_m^{\alpha\beta}
=\frac1{m^3}\sum_{a\in\{0,\ldots,m-1\}^3}
 \sum_{z\in\mathbb Z^3}
 E_{\nu_m}\operatorname{Cov}_{\kappa_m^\eta}
             (\tau_a^\alpha,\tau_{a+z}^\beta).
\tag{LC25}
\]
All sums converge absolutely. Indeed (LC2), DSS and the fixed finite supports give a uniform exponential bound on these conditional covariances. The matrix is positive semidefinite as a limit of covariance matrices.

### 6.1 Conditional cumulants and the ergodic variance

For every fixed \(n\), conditional connected cumulants of local observables have a uniform summable diameter bound
\[
|\kappa_{\eta}(\tau_{x_1}^{\alpha_1},\ldots,
                           \tau_{x_n}^{\alpha_n})|
\le C_{n,m}\exp\{-c_{n,m}\operatorname{diam}(x_1,\ldots,x_n)\}.
\tag{LC26}
\]
Here is a direct proof. Join the insertion centers by a minimum spanning tree and cut its longest edge. The two resulting groups have mutual distance at least that edge length, which is at least the diameter divided by \(n-1\). For bounded products of observables in the two groups, (LC2) and the hidden mass bound their covariance exponentially in the separation; fixed support enlargements change only the constant. In the moment-cumulant polynomial replace each crossing moment by the product of its two group moments. All remaining terms then describe two independent groups and their full connected cumulant is exactly zero. The errors are bounded by the preceding covariance estimate, with a constant depending on fixed \(n\). Repeated centers or intersecting supports are covered by enlarging that constant. Summing the resulting exponential over relative centers is finite.

It follows for a finite list of Schwartz probes that every conditional cumulant of order \(n\ge3\) of the corresponding \(Z_R\) is uniformly
\[
O_{n,m,f}(R^{3-3n/2})=o(1).
\tag{LC27}
\]
One may bound all but one source weight by their suprema and sum the remaining Schwartz envelope; (LC26) pays the relative-center sum.

For the second cumulant, first restrict the relative displacement in (LC25) to a finite set. The record law is ergodic under \(m\mathbb Z^3\), by Section 2. The weighted ergodic theorem on each cell residue therefore gives, in probability and in \(L^1(\nu_m)\),
\[
\operatorname{Cov}(Z_R^\alpha(f),Z_R^\beta(g)\mid\eta)
\longrightarrow\Gamma_m^{\alpha\beta}\int_{\mathbb R^3}fg.
\tag{LC28}
\]
The exponentially summable displacement tail is uniform in the record, so it may be removed after that limit. Schwartz weights are obtained by truncation, with the same tail bound.

The conditional bounded-difference estimate supplies uniform sub-Gaussian bounds for every fixed linear combination of the probes. Combining (LC27)--(LC28) with the moment-cumulant formulas gives all conditional moments of that combination converging in \(L^1\) to its Gaussian moments. The sub-Gaussian exponential bound justifies the characteristic-function series uniformly. Hence
\[
E[e^{iZ_R(f)}\mid\mathcal Q_m]
\longrightarrow
\exp\left\{-\frac12\sum_{\alpha,\beta}
\Gamma_m^{\alpha\beta}\int f_\alpha f_\beta\right\}
\quad\text{in }L^1(\nu_m).
\tag{LC29}
\]
There is no mixing-rate assumption on the critical record in this argument; ergodicity is used for the variance and the conditional mass is used for higher cumulants.

For field tightness, (LC15)--(LC16) at \(\Delta=3/2\) give a uniform conditional second moment in \(H_{q_0,\rho_0}\), for fixed \(q_0>3/2,\rho_0>3\). The inclusion into \(H_{q_1,\rho_1}\) is compact if \(q_1>q_0\) and \(\rho_1>\rho_0\): truncate space, use the local Rellich inclusion, and bound the spatial tail by the ratio of the weights. Conditional Markov's inequality thus gives uniform tightness in the latter separable Hilbert space. A countable set of probe characteristic functions and (LC29) identify its conditional law in probability. In particular the whole field converges to a vector of white noises with covariance \(\Gamma_m\), and hence also in \(\mathcal S'\).

The convergence is independent of the record in the following strong and useful sense. For **any** sequence of record-measurable \(B_R\) with \(|B_R|\le1\),
\[
E[B_R e^{iZ_R(f)}]
-E[B_R]\exp\left\{-\tfrac12\sum_{\alpha,\beta}
\Gamma_m^{\alpha\beta}\int f_\alpha f_\beta\right\}
\longrightarrow0.
\tag{LC30}
\]
This follows directly from the \(L^1\) conditional limit, and allows the record observable itself to vary with the macroscopic scale. It does not require that observable to have a limiting law.

For the spin observable \(\tau_x=\sigma_x\), the white-noise variance is strictly positive:
\[
\Gamma_m^{\sigma\sigma}
\ge (1-m^{-3})\operatorname{sech}^2(6\beta_c)>0.
\tag{LC31}
\]
To see this, conditional FKG makes all hidden spin covariances nonnegative, and conditioning further on all neighboring spins gives conditional single-site variance at least \(\operatorname{sech}^2(6\beta_c)\). The retained sites have zero conditional variance. Averaging the diagonal over one cell gives (LC31).

This also shows why a universal deterministic conditional reconstruction theorem cannot include \(\Delta\ge3/2\): for a nonzero nonnegative spin profile, the residual variance is bounded below by a constant times \(R^{2\Delta-3}\). The subcritical-dimensional disappearance in (LC23) and the white-noise sector in (LC29) are compatible descriptions of the same actual hidden fluctuations at different normalizations.

## 7. Actual joint magnetic and thermal Fisher information

For this stronger information statement, use the companion's massive interval
\[
0\le k_e\le b_m:=\beta_c+\varepsilon_m,
\qquad \varepsilon_m>0,
\qquad \chi_m^+:=\sup_x\sum_yG_{H_m,b_m}(x,y)<\infty.
\tag{LC32}
\]
Consider the original observables
\[
F_i=\sum_x v_{i,x}\sigma_x+
             \sum_{e=\{x,y\}}a_{i,e}\sigma_x\sigma_y.
\tag{LC33}
\]
Their coefficient arrays are summable. Let \(\Theta\) be any convex parameter set containing zero such that
\[
0\le \beta_c+\sum_i\theta_i a_{i,e}\le b_m
\quad\text{for every edge and every }\theta\in\Theta.
\tag{LC34}
\]
Magnetic fields are unrestricted. Once the point record is fixed, edges touching one retained spin become actual magnetic fields and hidden-hidden edges retain the displayed pair couplings. DSS and monotonicity bound the conditional spin covariance by \(G_{H_m,b_m}\).

For \(v\cdot F\), its hidden-site oscillation is at most the absolute combined magnetic coefficient plus the sum of the absolute combined coefficients of its at most six incident edges. Cauchy--Schwarz over these seven terms and (LC2) give
\[
\operatorname{Cov}_\theta(F\mid\eta)
\preceq 7\chi_m^+(A_v+2A_e)
\preceq d_m I,
\quad
d_m=7\chi_m^+\|A_v+2A_e\|_{\rm op},
\tag{LC35}
\]
where \((A_v)_{ij}=\sum_xv_{i,x}v_{j,x}\) and
\((A_e)_{ij}=\sum_ea_{i,e}a_{j,e}\). Including retained sites in the sums only enlarges the bound. Counting each edge twice explains the factor two.

The exact conditional variance identity for the actual score therefore yields
\[
\boxed{
0\preceq\mathcal I_F(\theta)-\mathcal I_Q(\theta)
=E_{\nu_\theta}\operatorname{Cov}_\theta(F\mid Q_m)
\preceq d_m I,\qquad\theta\in\Theta.
}
\tag{LC36}
\]
The convexity of \(\Theta\) pays the line integrals from zero, so RF36--RF41 also hold on \(\Theta\) with \(d=d_m\). In particular the two conditional reconstruction entropies improve to \(d_m|\theta|^2/2\) in both directions. This is an actual magnetic/thermal experiment, including anisotropic and signed bond profiles; its score is the physical conditional expectation at \(\theta\), not the zero-source predictor under its own tilt.

For fixed smooth profiles with coefficient amplitudes \(R^{\Delta_i-3}\), \(\Delta_i<3/2\),
\[
d_{m,R}\le C\chi_m^+\sum_iR^{2\Delta_i-3}.
\tag{LC37}
\]
On a logarithmic spacing with \(\chi_m^+\le R^\eta\) and \(\varepsilon_m\ge cR^{-\eta}\), choose a parameter radius \(T_R\) such that
\[
T_R R^{\Delta_*-3}=o(R^{-\eta}),\qquad
T_R^2R^{\eta+2\Delta_*-3}\longrightarrow0.
\tag{LC38}
\]
Then the whole ball lies in (LC34) for large \(R\), the experiment reconstruction error tends to zero, and its full Fisher loss tends to zero. Such growing radii exist whenever \(\eta<3-2\Delta_*\). The more restrictive choice in (LC22) already suffices for a common field-and-experiment construction.

## 8. Boundaries and sources

The geometric premise remains the actual-model PM mass theorem. Its primary references are Aizenman--Grimmett's local current comparison, quasi-transitive sharpness, and [Ding--Song--Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3); their exact adopted scopes are recorded in normalization-10. The same-batch quantitative companion strengthens that premise with explicit constants and a thermal interval. No statement here applies pair-Ising correlation inequalities to a generated multispin effective Hamiltonian.

The covariance domination (LC2), exposure proof, local-composite payment, barycentric field construction, and conditional cumulant argument are written out above. The Hilbert Gaussian-randomization method and the bounded-range record entropy calculation are explicitly reused from SF and RF. Their standard mechanisms are not counted again as new discoveries.

The two covariance statements are deliberately distinct. Equation (LC3) concerns arbitrary local observables in an actual pair model. Equation (LC7) gives their sub-Gaussian residual at the base conditional model. Only the separately checked pair-coupling interval (LC34) permits the all-parameter Fisher claim (LC36). General overlap posterior measures do not fall under that check.

Concurrent main `9445dbf4a3770ca71967905a4138dee24d1b91f6` adds session-2's Bałaban batch. Its README, the opening outcome of balaban-nonlinear-flow, and the beginning and Sections 6--8 of balaban-hidden-flow were read to identify overlap. The latter separately records the same qualitative fixed-period mass and repeated-decimation conclusion as PM/QL and explicitly credits the concurrent PM/QL result. Its Section 7 proves that the hidden susceptibility cannot remain period independent; the companion HP result in this batch supplies the stronger cell-volume lower rate and an exponential upper rate. None of the new finite-memory certificate, scalar-pressure comparison, or nonlinear block-flow assertions is imported as a premise of this note. All concurrent files are preserved.

The result does not identify the Ising energy scaling dimension, construct a renormalized stress tensor, pay stress contact counterterms, or prove a continuum Ward identity. A dimension-three stress field lies outside (LC23). The hidden white noise is a conditional ultraviolet sector; the unknown non-Gaussian critical law remains in the actual retained record. Neither this separation nor the universal local-operator transfer gives a positive macroscopic Binder floor, a fixed pure-power amplitude, or the full conformal limit required by the original problem.
