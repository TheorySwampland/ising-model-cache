# Positive collective channels: curvature obstruction and an exact Gaussian coordinate

Date: 2026-10-29 (UTC). Research note for Phase 2, session 5. Author derivation, not an independent review or a literature-priority claim. Baseline: main `56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit entry and root guide were read. Other units are read only. The original law throughout is the exact zero-field critical nearest-neighbor Ising law on Z^3.

## 1. Result and scope

A positive stochastic block-magnetization channel removes incompatible output labels. Gaussian smoothing gives one real retained coordinate per block with an exact smooth full finite-window action. A normalization obstruction prevents a direct inheritance of the ferromagnetic hidden-model estimates:

* If a positive normalized channel depends on a block only through its total magnetization and every output-conditioned original-spin law satisfies the FKG lattice condition, the channel is uninformative. This means log-supermodularity/attractive one-site conditionals, not merely positive association.
* Quantitatively, distinguishability of nearby magnetizations forces negative conditional mixed curvature. The Gaussian channel attains the Hellinger-affinity bound exactly.
* After actual variance normalization, Gaussian finite-window actions are precompact locally in every smooth derivative. Complete action scores have dimension-free actual-law Lp bounds and an exact square-summable spatial telescope.
* For every finite Gaussian noise variance, adjacent L-cubes nevertheless have output log cross-odds approaching at least `4 beta_c L^2`. Every bounded non-singleton interaction representing the entire output law therefore has per-block supremum-norm budget at least `beta_c L^2`, allowing arbitrary single-site terms and interaction ranges.

The final two conclusions coexist. They separate a weaker actual-law action topology from the uniform interaction topology in the present strong-core theorem. No hidden mixing, localized compressed interaction, critical fixed point, or original conformal-limit proposition is proved.

## 2. Positive normalization versus posterior lattice condition

Let B contain N spins and a pair u,v that are not nearest neighbors. Put

\[
M_B=\sum_{x\in B}\sigma_x\in\{-N,-N+2,\ldots,N\}.
\tag{PC1}
\]

On an output space `(Y,rho)`, let

\[
K(dy\mid\sigma_B)=k_y(M_B)\rho(dy),\quad
k_y(m)>0,\quad \int k_y(m)\rho(dy)=1.
\tag{PC2}
\]

Positivity and finiteness hold on a common rho-full set for all finitely many magnetizations. Write `ell_y(m)=log k_y(m)`. Applying this channel to disjoint blocks leaves the original spin marginal unchanged; the posterior receives log-likelihoods `ell_y(M_B)`.

Fix all spins except u,v, and let m be the magnetization of the N-2 other spins in B. The mixed four-point difference of the posterior log density is

\[
\log w(++ )+\log w(-- )-\log w(+-)-\log w(-+)
 =\ell_y(m+2)+\ell_y(m-2)-2\ell_y(m).
\tag{PC3}
\]

The original Hamiltonian contributes zero: u,v have no common original edge, and all their other original interactions become linear fields. Observations on other disjoint blocks cancel. Varying the fixed spins lets m visit all `-N+2,...,N-2` in steps of two.

The posterior FKG lattice condition therefore requires

\[
k_y(m)\le\sqrt{k_y(m-2)k_y(m+2)}.
\tag{PC4}
\]

Integration and Cauchy-Schwarz give

\[
1\le\int\sqrt{k_y(m-2)k_y(m+2)}\rho(dy)\le1.
\tag{PC5}
\]

Equality forces `k_y(m-2)=k_y(m+2)` almost everywhere, and equality in the first inequality forces `k_y(m)` to equal them. Iterating along the chain proves:

> **Normalized collective-channel obstruction.** Under PC2, if the output-conditioned original-spin law satisfies the FKG lattice condition for every output, or almost every output, then `k_y(m)` is independent of m almost everywhere. The output contains no block-magnetization information.

This does not assert a failure of every possible positive-association inequality for a posterior that violates the lattice condition. It does not cover channels retaining positional information beyond M_B.

For example, `exp(h y M_B)` with binary y looks ferromagnetic but is not a normalized channel. The correct kernel is

\[
k_y(m)=\frac{e^{hym}}{2\cosh(hm)}.
\tag{PC6}
\]

Its normalizing term `-log cosh(hm)` supplies negative mixed curvature. Omitting it changes the original spin marginal by a factor `2 cosh(hM_B)`. Likewise a noisy random-site reveal, with the site index retained, adds only a one-site field; discarding the index produces the collective likelihood `(1+y alpha m/N)/2`, to which PC3 applies. Mixtures of attractive posteriors need not remain log-supermodular after that index is discarded.

## 3. A quantitative information cost in mixed curvature

Define

\[
\kappa=\sup_m\operatorname*{ess\,sup}_y
 [2\ell_y(m)-\ell_y(m-2)-\ell_y(m+2)]_+.
\tag{PC7}
\]

When kappa is finite,

\[
k_y(m)\le e^{\kappa/2}\sqrt{k_y(m-2)k_y(m+2)}.
\tag{PC8}
\]

Writing K_m for the output probability measure at magnetization m, integration yields

\[
\operatorname{Aff}(K_{m-2},K_{m+2})
 :=\int\sqrt{k_y(m-2)k_y(m+2)}\rho(dy)
 \ge e^{-\kappa/2}.
\tag{PC9}
\]

Consequently,

\[
\|K_{m-2}-K_{m+2}\|_{\rm TV}
 \le\sqrt{1-\operatorname{Aff}^2}
 \le\sqrt{1-e^{-\kappa}}.
\tag{PC10}
\]

Distinguishability at least v therefore requires `kappa>=-log(1-v^2)`. This is a cost in a conditional four-point difference; no pairwise representation of the general likelihood is assumed.

For a permitted chain `m_j=m_0+4j`, `j=0,...,r`, use `H(P,Q)^2=2-2 Aff(P,Q)`. The Hellinger triangle inequality gives

\[
\|K_{m_0}-K_{m_r}\|_{\rm TV}
 \le r\sqrt{2(1-e^{-\kappa/2})}\le r\sqrt\kappa.
\tag{PC11}
\]

Constant TV separation across D=4r forces `kappa>=16v^2/D^2`. Along such a permitted step-four chain, a magnetization channel resolving scale s must introduce curvature of order `s^{-2}` somewhere. This need not be a large row perturbation: a dense pair term of that strength can have row sum of order `N/s^2`. The theorem forbids an exact ferromagnetic inheritance shortcut, not every treatment of a small non-ferromagnetic term.

## 4. A true one-real-coordinate Gaussian block transform

Partition Z^3 into cubes

\[
B_z=Lz+\{0,\ldots,L-1\}^3,\quad N=L^3,\quad
X_z=M_{B_z}/s_L,\quad Y_z=X_z+\tau Z_z,
\tag{PC12}
\]

where `s_L>0`, `tau>0`, and Z_z are independent standard Gaussians, independent of the exact original Ising field. Every finite output density is strictly positive.

For finite Lambda, the complete marginal density and log density relative to independent centered variance-tau^2 Gaussians are

\[
\begin{split}
p_\Lambda(y)&=\varphi_\tau^\Lambda(y)
 \mathbb E_\mu\exp\left\{\tau^{-2}\sum_{z\in\Lambda}y_zX_z
       -(2\tau^2)^{-1}\sum_{z\in\Lambda}X_z^2\right\},\\
H_\Lambda(y)&=\log[p_\Lambda(y)/\varphi_\tau^\Lambda(y)].
\end{split}
\tag{PC13}
\]

The expectation uses the full joint original law. No independent-block approximation occurs. These finite-window actions are consistent but, by themselves, do not supply a uniformly summable infinite-volume interaction.

The posterior original-spin likelihood is

\[
\sum_{z\in\Lambda}
 \left[\frac{y_zM_{B_z}}{\tau^2s_L}
       -\frac{M_{B_z}^2}{2\tau^2s_L^2}\right].
\tag{PC14}
\]

Since `M_B^2=N+2 sum_{u<v in B} sigma_u sigma_v`, its within-block couplings are

\[
J^{\rm post}_{uv}=\beta_c\mathbf1_{u\sim v}
                 -\frac1{\tau^2s_L^2},\qquad u,v\in B.
\tag{PC15}
\]

Cross-block original edges stay unchanged. The non-neighbor couplings are strictly negative, so Ding-Song-Sun's ferromagnetic-field comparison cannot be applied by treating the posterior as only a field perturbation.

The channel has

\[
\ell_y(m+2)+\ell_y(m-2)-2\ell_y(m)
 =-\frac4{\tau^2s_L^2},\qquad
\kappa=\frac4{\tau^2s_L^2}.
\tag{PC16}
\]

The Gaussian means at m-2 and m+2 differ by `4/s_L`; their affinity is

\[
\exp\left[-\frac{(4/s_L)^2}{8\tau^2}\right]=e^{-\kappa/2}.
\tag{PC17}
\]

Thus PC9 is sharp for the Gaussian channel.

## 5. Complete-action smoothness and an actual-law weak norm

In this section use actual variance normalization

\[
s_L^2=\mathbb E_\mu M_{B_0}^2,\qquad
\mathbb EX_z=0,\quad \mathbb EX_z^2=1.
\tag{PC18}
\]

No power-law asymptotic of s_L is assumed.

### Finite-window compactness

For `d=|Lambda|`, Jensen in PC13 gives

\[
p_\Lambda(y)\ge\varphi_\tau^\Lambda(y)e^{-d/(2\tau^2)}.
\tag{PC19}
\]

Gaussian convolution gives, for every multi-index alpha,

\[
\|\partial^\alpha p_\Lambda\|_\infty
 \le\|\partial^\alpha\varphi_\tau^\Lambda\|_\infty
 \le C_{\alpha,d}\tau^{-d-|\alpha|}.
\tag{PC20}
\]

For fixed d,tau and compact y-set, these bounds control every derivative of `log p_Lambda` and H_Lambda uniformly in L and the microscopic alphabet. Tightness follows from `E Y_z^2=1+tau^2`. Arzela-Ascoli and a countable diagonal give subsequential `C^infinity_loc` convergence of all finite-window complete actions, with positive consistent limiting densities. This is full finite-window action compactness, but has no growing-window bound, spatial locality rate, or uniqueness conclusion.

### Exact score and Hessian identities

Differentiating PC13,

\[
\begin{split}
\partial_{y_z}\log p_\Lambda(y)
 &=-\tau^{-2}(y_z-\mathbb E[X_z\mid Y_\Lambda=y])
 =-\tau^{-1}\mathbb E[Z_z\mid Y_\Lambda=y],\\
\partial_{y_z}H_\Lambda(y)
 &=\tau^{-2}\mathbb E[X_z\mid Y_\Lambda=y],\\
\partial_{y_z}\partial_{y_w}H_\Lambda(y)
 &=\tau^{-4}\operatorname{Cov}(X_z,X_w\mid Y_\Lambda=y).
\end{split}
\tag{PC21}
\]

The posterior is exactly PC14. No sign or spatial decay is assigned to its covariance. Conditional Jensen gives, for p>=1,

\[
\|\partial_{y_z}\log p_\Lambda(Y_\Lambda)\|_{L^p}
 \le\tau^{-1}\|Z\|_{L^p},\qquad
\|\partial_{y_z}H_\Lambda(Y_\Lambda)\|_{L^2}\le\tau^{-2}.
\tag{PC22}
\]

Without PC18 the second right side is `tau^{-2}||X_z||_2`. These are bounds on the full log density, with every multi-block dependence present.

Let `Q_R={z:|z|_infinity<=R}` and

\[
h_R=\partial_{y_0}H_{Q_R}(Y_{Q_R})
   =\tau^{-2}\mathbb E[X_0\mid Y_{Q_R}].
\tag{PC23}
\]

This L2-bounded martingale has the exact telescope

\[
h_\infty=h_0+\sum_{R\ge1}(h_R-h_{R-1})\quad\hbox{in }L^2,
\]

\[
\|h_0\|_2^2+\sum_{R\ge1}\|h_R-h_{R-1}\|_2^2
 =\|h_\infty\|_2^2\le\tau^{-4}.
\tag{PC24}
\]

The radius-R increment depends only on `Y_{Q_R}`. The same increments occur for the Lebesgue scores `h_R-Y_0/tau^2`, another martingale, and therefore

\[
\sum_{R\ge1}\|h_R-h_{R-1}\|_2^2
 \le\min\{\tau^{-4},\tau^{-2}\}.
\tag{PC25}
\]

PC22-PC25 define explicit actual-law weak complete-score control independent of the block alphabet. They give no rate for the radius tail and no exponential weight. Independently truncating each centered score telescope need not be the gradient of a common finite-range action. This is control of the exact scores, not an unproved Gibbs-potential decomposition.

Convexity of relative entropy for the Gaussian mixture also gives

\[
D(\mathcal L(Y_\Lambda)\|\gamma_\tau^\Lambda)
 \le\frac1{2\tau^2}\sum_{z\in\Lambda}\mathbb EX_z^2
 =\frac{|\Lambda|}{2\tau^2}\quad\hbox{under PC18}.
\tag{PC26}
\]

The general unnormalized form is included. No reverse-KL estimate is asserted.

## 6. Full-action surface cost survives finite Gaussian noise

Return to arbitrary s_L>0. Let B,C be adjacent L-cubes sharing L^2 nearest-neighbor edges. Define the four positive finite-energy probabilities

\[
\pi_{ab}=\mu(\sigma_x=a\ \forall x\in B,
              \ \sigma_x=b\ \forall x\in C),\quad a,b\in\{+1,-1\}.
\tag{PC27}
\]

In a finite-volume original Ising model, restrict each block to be constant and sum the exterior. The direct B-C edges contribute `exp(beta_c L^2 ab)`. Remove those direct edges. Contracting each constant block to one macrospin leaves a ferromagnetic model, so its two-macrospin marginal has nonnegative covariance, equivalently nonnegative log cross-odds. Passing to the original infinite-volume free state gives

\[
\log\frac{\pi_{++}\pi_{--}}{\pi_{+-}\pi_{-+}}
 \ge4\beta_cL^2.
\tag{PC28}
\]

All other outputs are integrated here. This argument does not condition exterior spins on other Gaussian records, under which ferromagnetism could fail.

Let p_BC be the true joint density of the two outputs, with every other output marginalized. For fixed L,s_L,tau, as t tends to infinity, `(at,bt)` selects precisely the constant-block event in PC27:

\[
p_{BC}(at,bt)=\varphi_\tau(t)^2
 e^{2tN/(\tau^2s_L)-N^2/(\tau^2s_L^2)}\pi_{ab}[1+o(1)].
\tag{PC29}
\]

The prefactor is the same for all four signs. Hence

\[
\lim_{t\to\infty}
 \log\frac{p_{BC}(t,t)p_{BC}(-t,-t)}
           {p_{BC}(t,-t)p_{BC}(-t,t)}
 =\log\frac{\pi_{++}\pi_{--}}{\pi_{+-}\pi_{-+}}
 \ge4\beta_cL^2.
\tag{PC30}
\]

There is an explicit finite-t version. A configuration differing from the relevant constant-block event at k spins has original marginal probability ratio at most `exp(12 beta_c k)`: at most 6k edges change and each edge contributes at most 2 beta_c. For k flips distributed between B,C, its Gaussian likelihood ratio is at most

\[
\exp\{k[-2t/(\tau^2s_L)+2N/(\tau^2s_L^2)]\}.
\]

Put

\[
q=\exp\{12\beta_c-2t/(\tau^2s_L)+2N/(\tau^2s_L^2)\}.
\tag{PC31}
\]

Summing flip subsets bounds each multiplicative remainder in PC29 between 1 and `(1+q)^{2N}`. Therefore

\[
\log\frac{p_{BC}(t,t)p_{BC}(-t,-t)}
           {p_{BC}(t,-t)p_{BC}(-t,t)}
 \ge4\beta_cL^2-4Nq.
\tag{PC32}
\]

For `0<epsilon<1`, it suffices to choose

\[
t\ge N/s_L+\tau^2s_L
       [6\beta_c+\tfrac12\log(4N/\epsilon)]
\tag{PC33}
\]

to make the error at most epsilon. The records can be extremely rare. The positive smooth marginal density makes the bound stable in open output neighborhoods, so an essential-supremum norm cannot discard it as an isolated null-point phenomenon.

### Bridge from marginal cross-odds to every complete interaction

Suppose any Gibbs representation of the entire output law has bounded non-singleton potentials with

\[
M_B=\sum_{A\ni B,\ |A|\ge2}\|\Phi_A\|_\infty<\infty.
\tag{PC34}
\]

Absorb arbitrary single-site terms, including Gaussian confinement, into a positive one-site reference rho_B. The full one-block conditional density with respect to rho_B is proportional to `exp(sum_{A containing B, |A|>=2} Phi_A)`. For every exterior eta and any two one-block values a,b,

\[
e^{-2M_B}\le q_B(a\mid\eta)/q_B(b\mid\eta)
             \le e^{2M_B}.
\tag{PC35}
\]

Conditioning only on `Y_C=c` mixes these full conditional densities over one common exterior distribution. The ratio envelope survives this mixture: multiply the denominator integrand by each bounding constant and integrate. Comparing c and d then cancels the one-site reference factors and yields

\[
\left|\log\frac{p_{BC}(a,c)p_{BC}(b,d)}
                  {p_{BC}(a,d)p_{BC}(b,c)}\right|\le4M_B.
\tag{PC36}
\]

The conditional argument holds almost everywhere; continuity of the actual marginal density, or neighborhoods in PC32, suffices for the limiting comparison PC30. Thus

\[
\boxed{\displaystyle
\sum_{A\ni B,\,|A|\ge2}\|\Phi_A\|_\infty\ge\beta_cL^2.}
\tag{PC37}
\]

If a strong-core plus remainder representation has remainder budget at most epsilon, the strong-core budget is at least `beta_c L^2-epsilon`. Neither arbitrary interaction range, potential gauge, nor arbitrary one-site reference measures remove this bound. It holds for every finite tau>0, including tau depending on L.

PC37 excludes a uniformly bounded-oscillation core for this Gaussian collective orbit. It does not exclude a one-real-coordinate description with an unbounded or weighted core. PC19-PC26 exhibit a weaker compactness/control regime which does not charge extreme outputs uniformly.

## 7. Exact preservation of nonlinear response; high-noise limitation

For every finite real source vector t,

\[
\log\mathbb E e^{\sum_z t_zY_z}
 =\log\mathbb E_\mu e^{\sum_z t_zX_z}
     +\tfrac12\tau^2\sum_z t_z^2.
\tag{PC38}
\]

All mixed cumulants of order at least three are exactly preserved. The covariance gains the known independent diagonal term. Thus this positive coordinate is not a Gaussian approximation to the nonlinear Ising response.

For uniform source, the coarse pressure is exactly

\[
p_{L,\tau}(t)=L^3P(t/s_L)+\tau^2t^2/2,
\tag{PC39}
\]

with P the original pressure increment per microscopic site; the usual vanishing boundary/volume error identifies it with the pressure in the critical state. No asymptotic form of P is assumed. Original critical susceptibility divergence, already used in GE, gives for every fixed finite L,s_L,tau

\[
\sum_z\operatorname{Cov}(Y_0,Y_z)
 =\frac{L^3}{s_L^2}\sum_xG(x)+\tau^2=\infty.
\tag{PC40}
\]

Hence small entropy/score estimates from large tau cannot imply summable susceptibility. PC37 independently explains their inability to control a uniform bounded-interaction class.

At variance normalization, let `D(X)=3-E X_0^4`. Gaussian addition gives

\[
3-\frac{\mathbb E Y_0^4}{(\mathbb E Y_0^2)^2}
 =\frac{D(X)}{(1+\tau^2)^2}.
\tag{PC41}
\]

For zero-field ferromagnetic magnetization the usual fourth-moment inequality gives `0<=D(X)<=2`. Taking tau to infinity to make the weak norms vanish drives the normalized fourth defect to zero. Fixed tau only reduces a possible nonzero defect by an explicit fixed factor; no such lower bound is proved for the actual Ising sequence.

## 8. Consequence for the next target

This is a concrete positive fixed-dimensional retained coordinate with an exact full action, posterior, curvature cost, finite-window compactness and actual-law score bounds. It resolves deterministic label-support incompatibility. It does not resolve compression in the uniform bounded interaction class: every informative magnetization-only channel leaves the exact posterior FKG-lattice-condition framework, and Gaussian smoothing retains a surface-size strong core on extreme output records.

A useful next theorem must prove spatial localization and composition in an explicitly weighted or actual-law complete-action class. PC24 gives square-summability without a radius rate; PC21 identifies the true posterior covariance to be controlled. Its negative rank-one block term must be handled directly. A channel retaining selected positional information can evade the magnetization-only theorem, but its information cost and complete hidden action require a separate estimate.

These results are compatible with [local-core-absorption.md](local-core-absorption.md) and [surface-fiber-renormalization.md](surface-fiber-renormalization.md): those theorems leave an unrestricted strong core, whereas PC3--PC11 and PC37 constrain its collective compression. The [boundary-information-barrier.md](boundary-information-barrier.md) gives a distinct area obstruction for reconstructing the complete microscopic conditional kernel.

## 9. Sources

PC1-PC41 are derived above. Original-Ising inputs are finite energy, ferromagnetic FKG/GKS after exterior integration, critical susceptibility divergence already sourced in GE, and the zero-field fourth-moment bound already used in CS. Gaussian score and entropy identities are proved directly; no I-MMSE theorem is needed.

A primary contextual reference consulted is Guo, Shamai and Verdu, *Mutual Information and Minimum Mean-square Error in Gaussian Channels*, [arXiv:cs/0412108](https://arxiv.org/abs/cs/0412108). It supplies context for the observation/estimation formulation, not an unproved input. The normalized-channel obstruction and extreme-output interaction estimate are author derivations; no priority claim is made.

