# Bounded local averages self-average under the actual weak microscopic sources

**Date:** 2026-10-28 (America/Los_Angeles).  
**Unit:** `critical-3d-ising-conformal-limit-phase-2-session-5`.  
**Continuation baseline:** `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.  
**Status:** new forward derivation from original critical uniqueness and finite conditional kernels. The complete ENTRY and root guide were reread. No unchanged proof is independently reviewed.

## 1. The source-concentration gap closes qualitatively

The random conditional covariance in TG can be replaced by its original-state mean under the actual real magnetic and thermal source priors, at a qualitative rate, without assuming a normalized energy Laplace envelope. The reason is local. At every fixed source parameter, the physical perturbation of each microscopic field and bond tends uniformly to zero. Critical uniqueness then makes every bounded local conditional law uniformly close to the original critical law on a sufficiently large but finite surrounding box.

This also controls distant covariances of bounded local records. A weighted sum with bounded total absolute weight and vanishing maximum weight therefore concentrates about its original-state mean. Evenness of the records is not required. The estimate covers signed thermal profiles, magnetic/thermal cross terms, and the volume-normalized conditional covariance matrix before multiplication by the actual normalization factors.

For the regular profiles in TG and CG, a useful explicit form is

\[
 \sup_{\theta\in K}
 \left\|W_R-E_\mu W_R\right\|_{L^2(\nu_{R,\theta})}
 \le C_K\left[
  \sqrt{m_+(r-a)+\delta_Rr^3+r^3/R^3}
       +m_+(r-a)+\delta_Rr^3\right],
\tag{WL1}
\]

where `K` is a fixed compact real source set, `a` is a fixed local-record radius, `delta_R<=C_K R^(-3/2)`, and `m_+(n)` is the original critical plus-boundary magnetization at the center of an `n`-radius cube. The same bound holds in `L1`. Taking `r=floor(R^(1/4))` makes the right side tend to zero, since original critical uniqueness gives `m_+(n)->0`.

The measures `nu_(R,theta)` may be the actual physical retained prior, the direct conditional-mean source prior, or the Gaussian-augmented source prior. Their local concentration is proved below by explicit original-spin lifts. No assertion that a generated retained interaction is ferromagnetic is used.

This is a bounded local-average theorem. It does not establish a uniform Laplace neighborhood, uniform unbounded moments for the complete normalized energy, a critical mixing exponent, or concentration of arbitrary global retained records. The companion [independent Gaussian source experiment](independent-gaussian-source-experiment.md) uses this input to prove the complete experiment and local energy-mark product comparison.

## 2. Original reference and an explicit finite-boundary modulus

Let `mu` be the critical, zero-field, nearest-neighbor Ising Gibbs state on `Z^3`, with coupling `beta_c`. The original critical state is unique. For

\[
 B_r(x)=\{y:\|y-x\|_\infty\le r\},\qquad
 v_r=|B_r|=(2r+1)^3,
\]

write `gamma_Delta^eta` for the original finite-volume conditional kernel with exterior spins `eta`, and define

\[
 m_+(r)=E_{\gamma_{B_r(0)}^{+}}\sigma_0.
 \qquad m_+(r)\downarrow0.
\tag{WL2}
\]

The last limit is the only critical long-distance input needed here. It follows from the original plus-state magnetization being zero and uniqueness; the primary source and exact scope are recorded in Section 10.

If a finite set `A` is contained in `B_a(x)` and `r>a`, then uniformly over every exterior configuration,

\[
 \left\|(\gamma_{B_r(x)}^\eta)_A-\mu_A\right\|_{\rm TV}
 \le |A|m_+(r-a).
\tag{WL3}
\]

Here and throughout, total variation is half the `L1` distance. To prove WL3, couple the original finite-volume Ising laws for all relevant boundary conditions between the all-minus and all-plus laws. One may construct this coupling by common single-site heat-bath updates: ferromagnetic conditional probabilities are increasing in both neighboring spins and boundary spins. The finite-state stationary limit preserves the order. Sampling an exterior configuration from `mu` and using the original DLR equation also couples `mu_A` between these same two extremes.

If two intermediate configurations disagree at a site in `A`, the extreme configurations disagree there. A union bound gives
`sum_(z in A)(E_+ sigma_z-E_- sigma_z)/2`.
Zero-field spin-flip symmetry makes this `sum_(z in A) E_+ sigma_z`.
The cube `B_(r-a)(z)` lies in `B_r(x)`. Original domain monotonicity with plus boundary bounds its center magnetization from above by `m_+(r-a)`, proving WL3.

This proves uniformity over **all** finite-box boundary records. It does not assume an exponential mixing bound, an infinite-volume rate, or a bound on a normalized source density.

## 3. Arbitrary small bounded local perturbations

The argument is useful beyond magnetic fields and pair couplings. Let a perturbed log weight add real interactions `Psi_A(sigma_A)` to the original Ising exponent. Assume a fixed finite interaction range and the site norm

\[
 \|\Psi\|_{\rm site}
 :=\sup_x\sum_{A\ni x}\|\Psi_A\|_\infty\le\delta.
\tag{WL4}
\]

Constants in an interaction may be omitted, since they have no effect on its normalized kernel. The perturbation may be inhomogeneous, signed, non-ferromagnetic, and multibody. The theorem applies to every Gibbs state for this perturbed specification; it does not require uniqueness of that perturbed state.

For a finite cube `Delta`, the difference of its conditional log weights is

\[
 U_\Delta^\eta(\sigma_\Delta)
   =\sum_{A:A\cap\Delta\ne\varnothing}
       \Psi_A(\sigma_\Delta\eta_{\Delta^c}),
 \qquad \|U_\Delta^\eta\|_\infty\le\delta|\Delta|.
\tag{WL5}
\]

The bound is uniform in `eta`. Every interaction touching `Delta` is counted at least once in the sum of the site norms over `Delta`.

For clarity, the elementary finite-kernel comparison is derived here. If `P_s` is the tilt of `P_0` by `exp(sU)`, with `osc U<=omega`, then for `F(s)=log E exp(sU)` one has `F''(s)=Var_(P_s)(U)<=omega^2/4`. Thus
`D(P_1||P_0)=int_0^1 sF''(s) ds<=omega^2/8`, and Pinsker gives `TV(P_1,P_0)<=omega/4`. Applying this with WL5 yields

\[
 \|\gamma_\Delta^{\Psi,\eta}-\gamma_\Delta^\eta\|_{\rm TV}
 \le\min\{1,\delta|\Delta|/2\}.
\tag{WL6}
\]

No attractiveness of `gamma^(Psi,eta)` is used. The only monotone comparison was between the original kernels in WL3.

For local records supported in radius `a`, put

\[
 e_a(r,\delta)
 =\min\left\{1,\ v_a m_+(r-a)+\frac{\delta v_r}{2}\right\}.
\tag{WL7}
\]

Combining WL3 and WL6 proves the uniform perturbed local-law estimate

\[
 \left\|(\gamma_{B_r(x)}^{\Psi,\eta})_A-\mu_A\right\|_{\rm TV}
 \le e_a(r,\delta),\qquad A\subset B_a(x).
\tag{WL8}
\]

If `nu` is any infinite-volume perturbed Gibbs state and `F_x` is a real record supported in `B_a(x)`, with `||F_x||_infty<=M`, its DLR equation gives the almost-sure conditional estimate

\[
 \left|E_\nu[F_x\mid\sigma_{B_r(x)^c}]-E_\mu F_x\right|
 \le2M e_a(r,\delta).
\tag{WL9}
\]

It follows also that `|E_nu F_x-E_mu F_x|<=2M e_a(r,delta)`.
First let `delta->0` at any fixed `r`, and then let `r->infinity`.
This proves uniform local-law convergence over all positions, inhomogeneous perturbations obeying WL4, choices of perturbed Gibbs state, and local records of the stated support and bound. Records themselves may depend on `R` and on the position.

For the finite-range bounded interactions used here, infinite Gibbs states exist by subsequential limits of finite-volume kernels; their finite conditional kernels depend on only finitely many exterior spins, so such limits satisfy DLR. In the actual finite-source application the normalized tilted measure is already explicitly defined, and no existence theorem is needed.

## 4. Covariance and concentration of diffuse weighted records

If `||x-y||_infty>r+a`, the record `F_y` is measurable outside `B_r(x)`. With both records bounded by `M`, WL9 gives

\[
\begin{split}
 |\operatorname{Cov}_\nu(F_x,F_y)|
 &=\left|E_\nu\left[
   (E_\nu[F_x\mid\sigma_{B_r(x)^c}]-E_\mu F_x)
                         (F_y-E_\nu F_y)\right]\right|\\
 &\le4M^2e_a(r,\delta).
\end{split}
\tag{WL10}
\]

At every separation, Cauchy--Schwarz also gives
`|Cov(F_x,F_y)|<=M^2`. This does not assert that a fixed perturbed state is mixing as the separation tends to infinity: the right side of WL10 is small in the joint limit `delta->0`, `r->infinity`, `delta r^3->0`. A small supercritical perturbation may still have several Gibbs states.

Let deterministic signed weights satisfy

\[
 W=\sum_x|w_x|<\infty,\qquad b=\sup_x|w_x|,
 \qquad A_w=\sum_xw_xF_x,
 \qquad\vartheta_w=\sum_xw_xE_\mu F_x.
\tag{WL11}
\]

Absolute summability makes these bounded random variables well defined. Splitting pairs at distance `r+a` and using WL9--WL10 proves

\[
\begin{split}
 |E_\nu A_w-\vartheta_w|
   &\le2MW e_a(r,\delta),\\
 \operatorname{Var}_\nu A_w
   &\le M^2Wb\,v_{r+a}+4M^2W^2e_a(r,\delta),\\
 \|A_w-\vartheta_w\|_{L^2(\nu)}
   &\le M\sqrt{Wb\,v_{r+a}+4W^2e_a(r,\delta)}
                   +2MW e_a(r,\delta).
\end{split}
\tag{WL12}
\]

For the near pairs, each fixed `x` has at most `v_(r+a)` possible `y`, and their absolute total weight is at most `b v_(r+a)`. For the far pairs, the total product of absolute weights is at most `W^2`. This proves the variance inequality without an independence or sign assumption on the records or their coefficients. The final line implies the same `L1` bound.

Consequently, for any sequence with uniformly bounded `M,W`, `delta_R->0`, and `b_R->0`,

\[
 \sup_{\nu_R}\|A_{w_R}-\vartheta_{w_R}\|_{L^2(\nu_R)}\longrightarrow0.
\tag{WL13}
\]

Choose any `r_R->infinity` for which `(delta_R+b_R)r_R^3->0`.
For example, apart from harmless integer and radius adjustments,
`r_R=(delta_R+b_R)^(-1/6)` works. The supremum in WL13 includes every perturbed Gibbs state obeying the stated microscopic site-norm bound. Neither translation invariance of those states nor evenness of the local records is needed.

## 5. Finite-volume and boundary conventions

WL8--WL12 hold unchanged for a finite-volume Gibbs law when each conditional cube `B_r(x)` used in the proof lies inside the physical volume where the original nearest-neighbor specification and the small perturbation are present. Boundary spins may be arbitrary or randomly mixed. Free boundary conditions are also allowed after excluding a sufficiently wide boundary strip so that omitted exterior bonds do not touch these conditional cubes.

For weights that reach this strip, let

\[
 W_{\rm bdry}(r)=
 \sum_{x:\,B_r(x)\text{ is not an admissible interior cube}}|w_x|.
\tag{WL14}
\]

Apply WL12 to the remaining weights. The discarded weighted variable differs from its original-state mean by at most `2M W_bdry(r)` deterministically. Thus the right side of the last line of WL12 acquires only this additional term, with `W,b` still bounded by their full values.

A sufficient finite-volume hypothesis is therefore
`W_bdry(r_R)->0` in addition to the conditions for WL13. For uniformly weighted records in a cube of side `O(R)`, a strip of width `r_R=o(R)` has weight `O(r_R/R)`. If the support is padded by at least `r_R` sites, the boundary term is zero. No assertion of convergence at sites deliberately kept on a physical boundary is made.

The primary application below starts with the given infinite-volume state and a finite-support source tilt, so it needs no physical-boundary correction. The finite-volume formulation states explicitly how to obtain the same conclusion when using original finite boxes.

## 6. Actual normalized magnetic and thermal sources meet the hypotheses

Use a fixed finite family of real statistics

\[
 T_{j,R}(\sigma)=\sum_x h_{x,R}^j\sigma_x
       +\sum_e a_{e,R}^j(\sigma_{e_-}\sigma_{e_+}-\gamma_e),
 \qquad\gamma_e=E_\mu\sigma_{e_-}\sigma_{e_+}.
\tag{WL15}
\]

The coefficients are deterministic and finitely supported. Signed coefficients and signed source parameters are permitted. For a fixed real source ball `||theta||<=H`, put

\[
 P_{R,\theta}(d\sigma)
 =\frac{e^{\theta^{\mathsf T}T_R(\sigma)}}
        {E_\mu e^{\theta^{\mathsf T}T_R}}\mu(d\sigma).
\tag{WL16}
\]

Each normalizer is finite because the finite-support statistic is bounded at each fixed `R`. Its size need not be bounded uniformly in `R`.

Write `h_x=(h_x^1,...,h_x^p)` and `a_e=(a_e^1,...,a_e^p)`, and assume

\[
 \epsilon_R:=\sup_x\left(\|h_{x,R}\|+
                       \sum_{y\sim x}\|a_{\{x,y\},R}\|\right)
       \longrightarrow0.
\tag{WL17}
\]

The constants `gamma_e` affect only normalization. The conditional kernels of WL16 are exactly those of the original model with fields `theta dot h_x` and bond increments `theta dot a_e`. Their perturbation norm in WL4 is at most `H epsilon_R`. This follows directly by disintegrating the bounded source weight over a finite cube: only source terms touching the cube affect its conditional density.

For the actual regular profiles in TG/CG, magnetic coefficients have the form `h_x^j=f_j(x/R)/sqrt(V_mag(R))`; the established original lower bound `V_mag(R)>=cR^(13/3)` gives `||h^j||_infty=O(R^(-13/6))`. Thermal coefficients are `a_e^j=c_e^(j,R)/sigma_(j,R)`, where the unnormalized signed profiles are uniformly bounded on `O(R^3)` edges and have squared coefficient norm comparable to `R^3`. The actual original signed-profile variance floor from TR23/TG4 gives

\[
 \sigma_{j,R}^2\ge q_*^2\|c^{j,R}\|_2^2\ge c_jR^3,
 \qquad q_*=\operatorname{sech}^2(6\beta_c)>0.
\]

Thus, uniformly over every fixed finite-dimensional real source ball,

\[
 \epsilon_R\le C R^{-3/2},\qquad
 \delta_R\le C_H R^{-3/2}.
\tag{WL18}
\]

No thermal coefficient sign restriction, variance cancellation assumption, or normalized energy Laplace bound enters WL18. Actual variance normalization remains fixed at the original zero-source law; it is not changed after tilting.

The same reasoning applies to absolutely summable Schwartz source coefficients, provided their absolute sums are finite at each fixed `R`. Their source statistics are then bounded by those sums, and finite conditional disintegration is justified by absolute convergence. For more general infinite inhomogeneous perturbations, WL4 and DLR can be used directly without asserting a global Radon--Nikodym density.

## 7. Conditional covariance: volume normalization and actual normalization

Retain the even parity `E` and write `tau=sigma_E`. At odd sites define the original conditional quantities

\[
 H_x=\beta_c\sum_{y\sim x}\tau_y,\qquad
 m_x=\tanh H_x,\qquad q_x=\operatorname{sech}^2H_x.
\]

Let `B_(R,x)(tau)` be a fixed-dimensional vector of bounded local records, supported in one fixed-radius neighborhood of `x`, with `sup_(R,x,tau)||B_(R,x)||<=C`. It is enough that only `O(R^3)` sites have a nonzero vector. In the thermal application its entries are the exact six-edge sums
`sum_(y~x)c_{xy}^{j,R} tau_y`; magnetic entries can be deterministic sampled profiles. No edge coefficient is frozen to a common neighboring value.

Define the volume-normalized conditional covariance and its original mean by

\[
 W_R(\tau)=R^{-3}\sum_{x\in O}
              q_x(\tau)B_{R,x}(\tau)B_{R,x}(\tau)^{\mathsf T},
 \qquad\overline W_R=E_\mu W_R.
\tag{WL19}
\]

Every matrix entry is a diffuse weighted average of bounded, fixed-radius local records. Take `w_x=R^(-3)` on the relevant sites; then `W=O(1)` and `b=R^(-3)` in WL11. Applying WL12 entrywise and using the fixed dimension proves

\[
\boxed{\quad
 \sup_{\nu_R:\,\|\Psi_R\|_{\rm site}\le\delta_R}
 \left(E_{\nu_R}\|W_R-\overline W_R\|_{\rm F}^2\right)^{1/2}
 \le C\left[
 \sqrt{e_a(r,\delta_R)+r^3/R^3}+e_a(r,\delta_R)\right].
 \quad}
\tag{WL20}
\]

The corresponding operator-norm `L1` bound is smaller. Odd cross records, if magnetic and thermal entries are combined, are covered by the same proof; the even-record covariance envelope from TG is not needed for this source-uniform qualitative result. Schwartz profiles are also covered if their deterministic coefficient envelopes give bounded total absolute weights and maximum weight `O(R^(-3))`, as verified by their sampled decay.

When the normalized conditional coefficient vector is
`c_(R,x)=R^(-3/2)D_R B_(R,x)` with a deterministic diagonal matrix `D_R`,

\[
 V_R=D_RW_RD_R,\qquad
 \Theta_R=E_\mu V_R=D_R\overline W_RD_R.
\tag{WL21}
\]

For actual thermal normalization, `(D_R)_(jj)=R^(3/2)/sigma_(j,R)`, bounded by the signed-profile variance floor. For the usual magnetic normalization, the analogous entry is `R^(3/2)/sqrt(V_mag(R))`, which is also bounded. Thus WL20 implies

\[
 \sup_{\theta\in K}
 \left\|V_R-\Theta_R\right\|_{L^2(P_{R,\theta})}
   \longrightarrow0.
\tag{WL22}
\]

WL20 is the stronger relative formulation: it controls `W_R` before multiplying by possibly vanishing normalization factors. No lower eigenvalue of `V_R` or asymptotic thermal variance exponent is assumed.

With WL18, choose `r_R=floor(R^(1/4))`, increasing it harmlessly when needed to exceed `a`. Then

\[
 e_a(r_R,\delta_R)
   \le C_H\left[m_+(r_R-a)+R^{-3/4}\right],
 \qquad r_R^3/R^3=O(R^{-9/4}),
\]

and WL20 gives the concrete original-boundary modulus

\[
 \eta_R\le C_H\left[
   \sqrt{m_+(r_R-a)+R^{-3/4}+R^{-9/4}}
       +m_+(r_R-a)+R^{-3/4}\right]\longrightarrow0.
\tag{WL23}
\]

This does not assign a polynomial rate to `m_+`. The finite-boundary function is evaluated at the prescribed `beta_c`; no numerical access or certification procedure for `beta_c` is claimed.

If the actual source-conditioned odd-spin variance is wanted, it is
`q_x^(theta)=sech^2(H_x+theta dot c_(R,x))`, not `q_x`. Since the derivative of `sech^2` is bounded in absolute value by two,
`sup_tau |q_x^(theta)-q_x|<=2H epsilon_R`.
Replacing `q_x` by this true sourced conditional variance in WL19 therefore changes the matrix uniformly by at most `C_H epsilon_R`. Thus its concentration about `overline W_R` has the same vanishing modulus with this additional paid term. The zero-source variance is not silently substituted for the sourced conditional variance.

## 8. The retained mean and Gaussian priors also satisfy the local hypothesis

The true covariance replacement needs concentration under several source priors, not only the original physical spin source. These priors have explicit small local lifts.

With the coefficients in WL15, the exact conditional coefficient at an odd site is the vector

\[
 c_{R,x}(\tau)=h_{x,R}+\sum_{y\sim x}a_{\{x,y\},R}\tau_y,
 \qquad\|c_{R,x}\|\le\epsilon_R.
\]

Up to the deterministic energy centers, the retained conditional mean and covariance are

\[
 M_R(\tau)=\sum_{y\in E}h_{y,R}\tau_y
                  +\sum_{x\in O}m_x(\tau)c_{R,x}(\tau),
 \qquad
 V_R(\tau)=\sum_{x\in O}q_x(\tau)c_{R,x}(\tau)c_{R,x}(\tau)^{\mathsf T}.
\tag{WL24}
\]

Let `nu=mu|_E` be the actual zero-source retained prior. The three retained source priors are

\[
\begin{split}
 \nu^{P,\theta}_R(d\tau)
   &\propto e^{\theta^{\mathsf T}M_R+k_R(\theta,\tau)}\nu(d\tau),\\
 \nu^{M,\theta}_R(d\tau)
   &\propto e^{\theta^{\mathsf T}M_R}\nu(d\tau),\\
 \nu^{G,\theta}_R(d\tau)
   &\propto e^{\theta^{\mathsf T}M_R+
                          \theta^{\mathsf T}V_R\theta/2}\nu(d\tau),
\end{split}
\tag{WL25}
\]

where exact conditional independence gives

\[
 k_R(\theta,\tau)=\sum_{x\in O}
 \left[\log\cosh(H_x+\theta^{\mathsf T}c_{R,x})
       -\log\cosh H_x-m_x\theta^{\mathsf T}c_{R,x}\right].
\tag{WL26}
\]

Each summand is nonnegative and at most `H^2 epsilon_R^2/2`, since the second derivative of `log cosh` lies in `[0,1]`. These formulas retain every local source term and every normalizer. The first prior is exactly the even marginal of the physical measure WL16; the third is exactly the retained prior after a physical source is applied to the source-independent conditional Gaussian augmentation.

For any one of the weights in WL25, multiply the original full-spin law `mu` by that same function of `sigma_E` and normalize. The resulting full-spin law has the indicated retained marginal. Its added interactions consist of even one-site terms, six-neighbor star terms from `theta dot M_R`, and, when present, the star terms from WL26 or from `theta^T V_R theta/2`. Their range is fixed. A site belongs to only a fixed number of these stars, so their site norms satisfy, uniformly for `||theta||<=H`,

\[
 \|\Psi_R^{M,\theta}\|_{\rm site}\le C H\epsilon_R,
 \qquad
 \|\Psi_R^{P,\theta}\|_{\rm site},\quad
 \|\Psi_R^{G,\theta}\|_{\rm site}
       \le C(H\epsilon_R+H^2\epsilon_R^2).
\tag{WL27}
\]

For the first prior one could alternatively use the original physical spin law itself, whose site norm was already paid after WL17. The zero-source conditional lift just described is useful because it treats all three priors uniformly. It is not asserted to equal the physical odd-spin source kernel; it only has exactly the same retained marginal.

WL27 does not claim that these generated star potentials remain ferromagnetic. WL6 compares their finite conditional kernels to the original critical ferromagnet solely by their bounded log-weight oscillation. Consequently WL20--WL23 hold for the retained records under **each** of the priors in WL25, uniformly on the fixed source set:

\[
\boxed{\quad
 \sup_{\|\theta\|\le H}\max_{A\in\{P,M,G\}}
 \|W_R-\overline W_R\|_{L^2(\nu_R^{A,\theta})}
       \le\eta_R\longrightarrow0,
 \qquad
 \|V_R-\Theta_R\|_{L^2(\nu_R^{A,\theta})}
       \le\|D_R\|^2\eta_R.
 \quad}
\tag{WL28}
\]

The same conclusion holds under bounded interpolations of the displayed local source potentials, because WL27 is stable under a bounded sum of them. This supplies the prior-level input for replacing their random local quadratic source correction by its deterministic covariance. It is a new way to pay the replacement required in TG7.2; no `L2` bound on the density of these priors relative to `nu`, and no uniform full-energy Laplace bound, is invoked.

## 9. Scope and consequences for the research route

The new ingredient is an explicit local continuity and covariance argument for the **actual source laws**. TG's original zero-source `O(R^(-1))` covariance concentration remains valid, but its source transfer through a normalized density is not used here. The present source-uniform bound can be much slower because only `m_+(r)->0` is required. It is qualitative unless an additional original finite-boundary magnetization rate is supplied.

The matrix statement before actual normalization is useful when some thermal variance factors grow faster than volume. Merely proving that `V_R` is absolutely small would not identify its relative covariance. WL20 instead controls the volume covariance first and then applies the exact deterministic normalization in WL21.

The hypotheses rule out several overextensions. Records have uniformly bounded microscopic support and magnitude, or are diffuse sums of such records with the explicitly paid weights. Source coefficients must vanish in the site norm. A macroscopic source with a few order-one microscopic coefficients is not covered. Finite-volume records near an imposed boundary require the boundary-mass payment in WL14. Complex source tilts are not probability measures and are not covered by this real-source argument. No uniqueness of a perturbed Gibbs state, uniform logarithmic Sobolev inequality, spectral gap, or critical power-law mixing estimate has been assumed.

Bounded covariance averages can therefore self-average under the source even when the complete source normalizer is large and its normalized density has no known uniform `L2` bound. This closes the particular real-source covariance gate left open in TG, while leaving the full energy's unbounded moment and conformal-limit questions unresolved.

## 10. Inputs and primary-source record

* Aizenman, Duminil-Copin and Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Theorem 1.2, Corollary 1.5, and Appendix B, Proposition B.1. The primary statements were opened and read at the scope used: the original three-dimensional nearest-neighbor ferromagnet has zero critical plus magnetization and a unique critical Gibbs state. The new inhomogeneous, multibody perturbation modulus here is derived from finite conditional kernels, rather than quoted as a theorem from that paper.
* Original ferromagnetic monotone boundary coupling is the same finite Ising FKG input used in MP and QL. Its concrete finite heat-bath construction and the local total-variation consequence are given in Section 2. No FKG claim is made for a perturbed generated star action.
* [thermal-conditional-reconstruction.md](thermal-conditional-reconstruction.md), TR22--TR23, and [thermal-gaussian-component.md](thermal-gaussian-component.md), TG1--TG8, TG17, TG24--TG26, and TG32--TG37: original checkerboard kernels, the signed thermal variance floor, the conditional covariance and its Gaussian source prior, and the source gate advanced here.
* [conditional-gaussian-source-experiment.md](conditional-gaussian-source-experiment.md), CG26--CG31: the exact magnetic/thermal coefficient vectors, source normalizations, bounded coefficient-square budget, and vanishing maximum microscopic coefficient. Its complete experiment comparison is not rederived here.

WL3--WL14, the source-uniform relative covariance estimate WL20--WL23, and its transfer to all the exact retained source priors in WL24--WL28 are the forward derivations of this note.
