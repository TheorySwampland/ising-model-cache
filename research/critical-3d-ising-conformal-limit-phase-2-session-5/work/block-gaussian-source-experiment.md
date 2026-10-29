# Boundary spins and a Gaussian energy vector per block

**Date:** 2026-10-28 (America/Los_Angeles).  
**Unit:** `critical-3d-ising-conformal-limit-phase-2-session-5`.  
**Continuation baseline:** `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`. The complete ENTRY and repository guide were reread.  
**Status:** forward fixed-block extension of WL/IG. The construction keeps exact unfrozen conditional means and pays freezing only for centered conditional residuals. No repeated RG closure is asserted.

## 1. Result

For every fixed integer `L>=8`, partition the original lattice into disjoint `L`-cubes and retain each cube's inner boundary spins. There is a complete local model on those retained spins plus **three Gaussian energy coordinates per cube**. Its zero-source boundary prior is the exact original marginal, and its Gaussian vectors are independent of all retained spins and of one another. Their covariance `G_L` is fixed by the original model and the block size, independently of the physical profiles and scale `R`.

The local energy readout keeps the exact original conditional mean of every bond. Its remaining Gaussian component is distributed equally over the block's interior-incident bonds in each direction. Consequently every smooth energy profile retains its exact unfrozen conditional mean. Only the centered conditional residual is averaged within a block, with a separately proved source-experiment error.

Let the physical experiment consist of finitely many smooth compact magnetic profiles and a fixed linearly independent family of smooth compact directional thermal profiles, with the actual normalizations in IG3. On every fixed compact real source set,

\[
 \Delta(\mathcal E_R^{\rm Ising},\mathcal E_{L,R}^{\rm block})
 \le C_{L,H}\left[R^{-3/22}+\eta_{L,R}(r)\right]\longrightarrow0
 \quad\text{for each fixed }L\ge8,
\tag{BG1}
\]

where the comparison kernels are source independent and

\[
\begin{split}
 e_{L,R}(r)&=m_+(r-a_L)+C_{L,H}R^{-3/2}(r+1)^3,\\
 \eta_{L,R}(r)&=C_{L,H}\left[
       \sqrt{e_{L,R}(r)+(r+1)^3/R^3}+e_{L,R}(r)\right],
 \qquad a_L=O(L).
\end{split}
\tag{BG2}
\]

For fixed `L`, take `r=floor(R^(1/4))>a_L`. Original critical uniqueness makes `m_+(r-a_L)->0`. No normalized energy Laplace envelope, volume-order thermal variance upper bound, or mixing exponent is assumed.

A sufficiently slow diagonal `L=L_R->infinity` then gives experiment error tending to zero while the retained spin density is
`[L_R^3-(L_R-2)^3]/L_R^3=O(1/L_R)` and the Gaussian component density is `3/L_R^3`. This is a count of retained coordinates, not a finite-bit claim for Gaussian variables. The diagonal has no asserted effective rate and does not form a proved iterative RG orbit.

## 2. Exact boundary decomposition and the directional energy vector

Use blocks `B_z=Lz+{1,...,L}^3`. For a block `B`, let `I_B=Lz+{2,...,L-1}^3` be its strict interior and `partial B` its inner boundary. Retain `xi_B=sigma_(partial B)` and write `nu_L` for the exact joint boundary marginal. Given all these records, the original strict interiors are independent, each with its original finite Ising kernel `gamma_(I_B)^(xi_B)`.

Let `E_B^k` consist of positively oriented bonds in direction `k` having at least one endpoint in `I_B`. Both endpoints belong to `B`. Every such bond belongs to exactly one block, while every remaining original bond has two retained endpoints. For the cubic geometry,

\[
 n_L=|E_B^k|=(L-1)(L-2)^2,\qquad
 Q_{B,k}=\sum_{e\in E_B^k}\sigma_{e_-}\sigma_{e_+},\qquad
 Q_B=(Q_{B,1},Q_{B,2},Q_{B,3}).
\tag{BG3}
\]

Define the exact conditional centered directional vector and covariance by

\[
 Y_B=Q_B-E_\mu[Q_B\mid\xi_B],\qquad
 C_B(\xi_B)=\operatorname{Cov}_{\gamma_{I_B}^{\xi_B}}(Q_B),
 \qquad G_L=E_\mu C_B(\xi_B).
\tag{BG4}
\]

The `Y_B` are independent given the complete boundary record, but their three components need not be independent. The eventual three-component Gaussian marks likewise keep their full covariance within a block; equivalently each is obtained from three independent standard normals by one fixed covariance square root. They obey `||Y_B||<=2sqrt(3)n_L` and `C_B<=3n_L^2 I_3` in the positive semidefinite order. Translation invariance of the original state makes `G_L` the same for every block.

## 3. A pointwise covariance floor for every boundary record

Put `q_*=sech^2(6 beta_c)>0`. In local block coordinates, choose one parity subset `O_B` of `{3,...,L-2}^3`. It contains at least `L^3/32` sites for `L>=8`; every chosen site's six neighbors are unpinned strict-interior spins.

For `v in R^3`, first condition on all interior spins outside `O_B`, as well as the given boundary. The chosen spins are conditionally independent and their conditional variances are at least `q_*`. The coefficient of the spin at `x in O_B` in `v dot Q_B` is
`A_x=sum_k v_k(sigma_(x+e_k)+sigma_(x-e_k))`.
The conditional-variance identity therefore gives

\[
 \operatorname{Var}(v\cdot Q_B\mid\xi_B)
 \ge q_*\sum_{x\in O_B}E[A_x^2\mid\xi_B].
\]

For each `x`, condition next on all spins other than its six neighbors. Those neighbors have no mutual nearest-neighbor edges, remain unpinned, and have conditional variances at least `q_*`. Hence
`E[A_x^2 | xi_B]>=2q_*||v||^2`. It follows that, for every raw boundary record,

\[
 \boxed{\quad
 c_\beta L^3I_3\preceq C_B(\xi_B)\preceq3n_L^2I_3,
 \qquad c_\beta=q_*^2/16,
 \qquad
 c_\beta L^3I_3\preceq G_L\preceq3n_L^2I_3.
 \quad}
\tag{BG5}
\]

No sign is asserted for an individual off-diagonal covariance. The proof retains the full three-dimensional covariance and uses only original finite-energy conditioning. Choosing the erased sites away from the boundary is essential: their neighbors must be free when the second variance lower bound is applied.

## 4. A conditional source perturbation lemma

The following elementary calculation pays both magnetic residual removal and thermal residual averaging. Suppose, given a retained record, independent blocks have real source increments `U_B` and changes `D_B`, centered under their original conditional laws, with
`|U_B|<=u_B`, `|D_B|<=d_B`, where the bounds are deterministic. Compare the block tilts by `U_B` and by `U_B+D_B`, keeping an arbitrary common retained source weight.

Let `k_B(t,s)=log E exp(tU_B+sD_B)` conditionally on the record. Under every real tilt, bounded ranges give
`|Cov(U_B,D_B)|<=u_Bd_B` and `Var(D_B)<=d_B^2`. Since both means vanish at the origin, integrate the derivative in the direction `D_B`, first from the origin to the current background tilt, and then over the added coefficient. This gives

\[
 \left|k_B(1,1)-k_B(1,0)\right|
      \le u_Bd_B+d_B^2/2.
\]

Each directed KL between the two conditional block laws is at most `d_B^2/2`, by the bounded-log-weight variance identity. Set

\[
 d^2=\sum_Bd_B^2,\qquad
 e=\sum_B(u_Bd_B+d_B^2/2).
\tag{BG6}
\]

The log ratio of the two conditional normalizers, summed over all blocks, has absolute value at most `e`, for **every** retained record. Thus the retained priors have each directed KL at most `e^2/2`. The exact entropy chain rule proves for the complete source laws

\[
 D(P\Vert\widetilde P),\ D(\widetilde P\Vert P)
        \le(d^2+e^2)/2,\qquad
 \|P-\widetilde P\|_{\rm TV}
        \le\tfrac12\sqrt{d^2+e^2},\qquad
 |\log Z_P-\log Z_{\widetilde P}|\le e.
\tag{BG7}
\]

The common retained source factor can be arbitrarily large. No bound on its normalizer or its density relative to the zero-source prior is used. In applications `U_B,D_B` already contain the chosen real source parameters, so all bounds below are uniform on the stated source ball.

## 5. Keep the exact mean and average only the centered thermal residual

Use the original finite source family and normalization from IG3:
magnetic profiles `f^j`, directional thermal profiles `g^a`, original cube magnetic standard deviation `s_R`, and original thermal standard deviations `sigma_(a,R)`. The adopted inputs give
`s_R^2>=cR^(13/3)` and `sigma_(a,R)^2>=c_aR^3`, including signed thermal profiles. Write
`M_R(xi)=E_mu[T_R | xi]` for the exact conditional mean of **every** original statistic, with its original edge coefficients and original centering retained.

### 5.1. Remove the magnetic residual in the actual thermal source

Given `xi`, the original magnetic and thermal residuals are sums of independent centered block functions. On a fixed real source ball, the magnetic residual source in one block has absolute value at most `C_H L^3/s_R`, and the thermal residual source has absolute value at most `C_H L^3 R^(-3/2)`. There are `O((R/L+1)^3)` affected blocks. Consequently, for fixed `L`,

\[
 \sum_Bd_{B,\rm mag}^2\le C_{L,H}R^{-4/3},\qquad
 \sum_Bu_{B,\rm th}^2\le C_{L,H},\qquad
 e_{\rm mag}\le C_{L,H}R^{-2/3}.
\tag{BG8}
\]

BG7 compares the complete original-spin source law to the law whose magnetic statistic is `M_R^mag(xi)` and whose thermal statistic is still exact. The directed KL errors are `O_(L,H)(R^(-4/3))`, TV is `O_(L,H)(R^(-2/3))`, and the relative log-normalizer error is `O_(L,H)(R^(-2/3))`. This is a bounded-block Hessian calculation in the actual mixed source, not an application of a zero-field covariance inequality to a thermally tilted state.

### 5.2. Directional block averages leave the complete mean unchanged

For every block and direction define the deterministic coefficient average

\[
 \overline g_{B,k}^{\,a,R}
 ={1\over n_L}\sum_{e=\{x,x+e_k\}\in E_B^k}g_k^a(x/R).
\tag{BG9}
\]

The exact centered thermal contribution of block `B` is

\[
 Z_{B,a}
 ={1\over\sigma_{a,R}}\sum_{k,e\in E_B^k}
   g_k^a(x_e/R)
      \left[\sigma_{e_-}\sigma_{e_+}
               -E_\mu[\sigma_{e_-}\sigma_{e_+}\mid\xi_B]\right].
\]

Its replacement is

\[
 \widetilde Z_{B,a}
 ={1\over\sigma_{a,R}}\sum_k\overline g_{B,k}^{\,a,R}Y_{B,k},
 \qquad
 \widetilde T_R^{\rm th}=M_R^{\rm th}+\sum_B\widetilde Z_B.
\tag{BG10}
\]

Both residuals are centered under the original conditional block law. All boundary-boundary bonds are already deterministic in the retained record and remain exactly in `M_R`. The conditional means of individual interior-incident bonds also remain weighted by their **unaveraged** original coefficients inside `M_R`.

Smoothness on the full original edge profile gives
`|g_k^a(x_e/R)-bar g_(B,k)^(a,R)|<=C_g L/R`.
For the source increments `U_B=u dot tilde Z_B` and
`D_B=u dot(Z_B-tilde Z_B)`, this gives

\[
 |U_B|\le C_HL^3R^{-3/2},\qquad
 |D_B|\le C_HL^4R^{-5/2},\qquad
 d^2\le C_HL^5R^{-2},\qquad e\le C_{L,H}R^{-1}.
\tag{BG11}
\]

For example, Cauchy--Schwarz bounds the first term in `e` by the product of the squared-sum budgets, of orders `L^3` and `L^5R^(-2)`. Applying BG7 proves a complete-source comparison on the original spin space:

\[
 D_{\rm sym}(P_{R,\rm magmean}^{\theta},
                         P_{L,R,\rm avres}^{\theta})
       \le C_{L,H}R^{-2},\quad
 \|P_{R,\rm magmean}^{\theta}-P_{L,R,\rm avres}^{\theta}\|_{\rm TV}
       \le C_{L,H}R^{-1},\quad
 |\log Z_{R,\rm magmean}-\log Z_{L,R,\rm avres}|
       \le C_{L,H}R^{-1}.
\tag{BG12}
\]

The comparison is by identity kernels and is uniform in the real source parameter. It avoids the uncontrolled operation of freezing the **full** thermal energy under its exponentially tilted law. The averaged difference here is centered separately inside every conditionally independent block; that centering is precisely what makes BG6--BG7 sufficient.

## 6. Gaussianization of independent bounded block vectors

CG's two-noise proof extends from independent centered Bernoulli increments to independent centered bounded vectors. The extension needed here is stated with its proof conditions.

Given a retained record, let `U_B in R^p` be independent and centered, with deterministic bounds

\[
 \|U_B\|\le\rho_B,\qquad
 b=\max_B\rho_B\to0,\qquad
 S=\sum_B\rho_B^2\le S_L<\infty.
\tag{BG13}
\]

Keep an arbitrary retained mean `M`, and compare the full source families for `M+sum U_B` and for `M+sum G_B`, where the `G_B` are conditionally independent centered Gaussians with the same conditional covariances. These covariances may be singular.

At every real tilt, each directional third cumulant of a bounded increment is at most `C rho_B^3`; this follows by bounding its third centered moment by `(2rho_B)^3`. Taylor expansion of its log-mgf, mean and covariance therefore has total remainders at most `C_H sum rho_B^3<=C_H bS`. The resulting retained-prior log-normalizer error is `O_H(bS)`, uniformly in the record, and each prior KL is `O_H(b^2S^2)`.

Under the actual source the centered increments still have bounded ranges and are independent. A Gaussian-density Lindeberg replacement at observation variance `t/2` matches their actual first two moments and has `L1` error at most `C_(p,H,S_L)b t^(-3/2)`. The third moments of the matching Gaussian increments have the same summed bound. The changes from the true tilted mean and covariance to the quadratic-Gaussian mean and covariance cost at most `C b(t^(-1/2)+t^(-1))`, already dominated by the displayed bound for `t<=1`.

Hoeffding's bounded-range estimate gives a uniform centered directional proxy `S_L` under every tilt. Their total mean is bounded by `H S_L`, by integrating the bounded covariance from the origin. Thus the fourth moments needed for maximal coupling are bounded uniformly in the record. The second half of the Gaussian observation noise gives, exactly as in CG14--CG16, directed observed KL errors at most
`C_(p,H,S_L)[b^2+b^(1/2)t^(-7/4)]`.

Finally, CG's zero-source observation/posterior inverse uses only the exponential-family identity and the added Gaussian noise, not Bernoulli coordinates. Its reconstruction cost is `O_H(sqrt(t))` in TV. With `t=b^(2/11)`, the source-independent comparison kernels therefore give

\[
 \Delta(\mathcal E^{\rm bounded\ blocks},\mathcal E^{\rm cond\ Gauss})
       \le C_{p,H,S_L}b^{1/11},\qquad
 |\log Z_P-\log Z_Q|\le C_H bS.
\tag{BG14}
\]

This proves the needed extension rather than assuming within-block spin independence. Only independence of the complete conditional block vectors is used.

For a mixed source family, append zero magnetic coordinates to the vector increments in BG13; the retained mean keeps every magnetic coordinate. In BG10, `U_B=tilde Z_B`. Uniformly in every raw boundary record, one can take

\[
 b\le C_gL^3R^{-3/2},\qquad S\le C_gL^3,
\tag{BG15}
\]

for `R>=L`, with constants depending on the fixed profile family and its signed variance floors. Thus BG14 gives experiment error `C_(L,H)R^(-3/22)` and log-normalizer error `C_(L,H)R^(-3/2)`. The conditional Gaussian realization may use three marks per block with covariance `C_B(xi_B)`, followed by the coefficient map from BG10.

## 7. Replace aggregate covariance under the actual mean source

Let `F_(B,R)` be the `p` by `3` matrix of the unnormalized averages in BG9, and let

\[
 D_R=\operatorname{diag}_a(R^{3/2}/\sigma_{a,R}),\qquad
 A_{B,R}=R^{-3/2}D_RF_{B,R}.
\]

The conditional Gaussian residual covariance and its relative volume form are

\[
\begin{split}
 W_{L,R}(\xi)&=R^{-3}\sum_BF_{B,R}C_B(\xi_B)F_{B,R}^{\mathsf T},\\
 \overline W_{L,R}&=R^{-3}\sum_BF_{B,R}G_LF_{B,R}^{\mathsf T},\\
 V_{L,R}(\xi)&=D_RW_{L,R}(\xi)D_R,\qquad
 \Theta_{L,R}=D_R\overline W_{L,R}D_R.
\end{split}
\tag{BG16}
\]

The actual normalizations make `||D_R||` bounded, but they need not be bounded below. No inverse bound for `D_R` is used in an error estimate.

For fixed `L`, periodic Riemann sums and the smoothness bound used only to identify the deterministic Gram limit give

\[
 (\overline W_{L,R})_{ab}
 =\int_{\mathbb R^3}(g^a(z))^{\mathsf T}
                  {G_L\over L^3}g^b(z)\,dz+O_L(R^{-1}).
\tag{BG17}
\]

This is not a replacement of the source statistics. BG5 and the assumed `L2` independence of the fixed thermal profiles make the limiting Gram matrix strictly positive. Thus for each fixed `L`, all sufficiently large `R` obey
`lambda_L I_p<=bar W_(L,R)<=Lambda_L I_p`, with finite positive constants. BG5 even supplies a lower bound through the fixed original-profile Gram and `c_beta`, independently of `L>=8`; no upper bound uniform in `L` is claimed.

Let the retained mean-source law be

\[
 \Gamma_{L,R}^{\theta}(d\xi)
 ={e^{\theta\cdot M_R(\xi)}\over Z_{M,L,R}(\theta)}\nu_L(d\xi).
\tag{BG18}
\]

Its lift to original spins is obtained by multiplying `mu` by this function of the retained boundary skeleton. The added complete local source potential has range `O(L)` and site norm at most `C_(L,H)R^(-3/2)`: each block conditional mean is a bounded function of its own finite boundary, multiplied by at most `O(L^3)` original source coefficients; remaining boundary-bond terms are already local. These potentials are not assumed ferromagnetic.

Each entry of `W_(L,R)` is a sum over block anchors of bounded local records of radius `O(L)`, with total absolute coefficient mass bounded at fixed `L` and maximum coefficient `O(R^(-3))`. WL's source-uniform weighted-record theorem therefore gives

\[
 \sup_{\|\theta\|\le H}
 E_{\Gamma_{L,R}^{\theta}}
       \|W_{L,R}-\overline W_{L,R}\|_{\rm F}
 \le\eta_{L,R}(r),
\tag{BG19}
\]

with BG2. All constants are fixed once `L`, the profile family, and the source set are fixed.

The conditional Gaussian experiment obtained from BG14, after projecting its marks to their total thermal residual `z`, is

\[
 \Gamma_{G,L,R}^{\theta}(d\xi)
         N(V_{L,R}(\xi)u,V_{L,R}(\xi))(dz),\qquad
 {d\Gamma_G^{\theta}\over d\Gamma^{\theta}}(\xi)
 ={e^{u^{\mathsf T}V_{L,R}(\xi)u/2}
       \over E_{\Gamma^{\theta}}e^{u^{\mathsf T}V_{L,R}u/2}}.
\tag{BG20}
\]

Projection is an exact sufficiency map for this source family; the inverse is the zero-source conditional Gaussian law of its local marks given `(xi,z)`. The quadratic exponents in BG20 are bounded uniformly in `R` at fixed `L,H`. BG19 therefore controls their normalized prior change and relative normalizer by `C_(L,H)eta_(L,R)`.

To compare the Gaussian laws, use the invertible map `z->D_R^(-1)z`. The covariance matrices become `W_(L,R)` and `bar W_(L,R)`, and the means become those matrices times `D_Ru`. The relative Gram lower bound, the Gaussian KL formula near `bar W`, and `TV<=1` off that neighborhood give the pointwise bound

\[
 \|N(V_{L,R}u,V_{L,R})-N(\Theta_{L,R}u,\Theta_{L,R})\|_{\rm TV}
     \le C_{L,H}\|W_{L,R}-\overline W_{L,R}\|_{\rm F}.
\tag{BG21}
\]

This is the same finite-dimensional Gaussian argument as IG21--IG23; it allows degeneracy on bad records and needs no lower bound on the actual-normalized `Theta_(L,R)`. Integrating and paying the prior term proves

\[
 \left\|Q_{L,R,*}^{\theta}
       -\Gamma_{L,R}^{\theta}\otimes
                      N(\Theta_{L,R}u,\Theta_{L,R})\right\|_{\rm TV}
       \le C_{L,H}\eta_{L,R}(r).
\tag{BG22}
\]

## 8. A universal three-mark local model and its complete action

For every block introduce `zeta_B~N(0,G_L)`, independently across blocks and independently of `xi~nu_L`. This defines the fixed-`L` zero-source model

\[
 I_L^0(d\xi,d\zeta)=\nu_L(d\xi)\prod_BN(0,G_L)(d\zeta_B).
\tag{BG23}
\]

Its covariance `G_L` and its local observable dictionary do not depend on `R`, the profile list, or the source parameter. Its complete action, up to configuration-independent constants, is

\[
 \mathcal H_L(\xi,\zeta)
 =-\beta_c\sum_{e:\,e_-,e_+\text{ retained}}\xi_{e_-}\xi_{e_+}
       -\sum_B\log Z_{I_B}^{\xi_B}
       +\frac12\sum_B\zeta_B^{\mathsf T}G_L^{-1}\zeta_B.
\tag{BG24}
\]

The original boundary-boundary bonds and the entire conditional interior partition function are retained. In block coordinates the boundary prior has the exact nearest-neighbor coupling between its vector records, together with its complete one-block boundary term. No multibody terms inside that partition function are discarded.

The local magnetic readout equals `xi_x` on retained sites and
`E_mu[sigma_x | xi_B]` on the strict interior. For a bond of direction `k`, define

\[
 \mathsf e_e(\xi,\zeta)=
 \begin{cases}
  E_\mu[\sigma_{e_-}\sigma_{e_+}\mid\xi_B]+\zeta_{B,k}/n_L,
                      &e\in E_B^k,\\
  \xi_{e_-}\xi_{e_+},&e\text{ has two retained endpoints}.
 \end{cases}
\tag{BG25}
\]

Summing the **original unfrozen** coefficient `g_k^a(x_e/R)` against BG25 gives exactly

\[
 T_{L,R}^{{\rm block},{\rm th}}
       =M_R^{\rm th}(\xi)+\sum_B A_{B,R}\zeta_B,
 \qquad T_{L,R}^{{\rm block},{\rm mag}}=M_R^{\rm mag}(\xi),
\tag{BG26}
\]

with the original energy centering. BG9 emerges because the same block mark is distributed over those bonds. The energy readout is a separate local observable, not the product of two magnetic readouts.

Under the physical source `(s,u)`, the model's law and normalizer are exactly

\[
\begin{split}
 I_{L,R}^{\theta}(d\xi,d\zeta)
   &=\Gamma_{L,R}^{\theta}(d\xi)
       \prod_BN(G_L A_{B,R}^{\mathsf T}u,G_L)(d\zeta_B),\\
 Z_{I,L,R}(\theta)
   &=Z_{M,L,R}(\theta)
                     e^{u^{\mathsf T}\Theta_{L,R}u/2}.
\end{split}
\tag{BG27}
\]

Its marks remain independent of the retained spins after the correctly normalized source is applied. Mapping them to `z=sum_B A_(B,R)zeta_B` makes BG27 exactly equivalent to the product experiment in BG22. Its inverse kernel is the zero-source Gaussian posterior of the local marks given `z`.

Compose those exact sufficiency kernels, the source-independent kernels from BG14, and the identity comparisons BG8/BG12. Total-variation data processing proves BG1. No direct TV comparison between an unsmoothed discrete residual and a continuous Gaussian is asserted. The posterior kernels are global and may depend on the chosen finite source family, even though the local baseline model and dictionary in BG23--BG25 are universal at fixed `L`.

The complete finite-R relative normalizer comparison is

\[
 \sup_{\|\theta\|\le H}
 \left|\log Z_R(\theta)-\log Z_{I,L,R}(\theta)\right|
 \le C_{L,H}\left[R^{-2/3}+R^{-1}+\eta_{L,R}(r)\right].
\tag{BG28}
\]

For pure thermal sources the `R^(-2/3)` term is absent. The residual averaging contributes the explicit `R^(-1)` term, even though the Gaussian replacement itself has a smaller `R^(-3/2)` log-normalizer cost. The model's zero-source thermal covariance differs from the original one by at most `O_L(R^(-1))`, from the same centered-residual comparison; exact equality should not be claimed after averaging coefficients.

## 9. Fixed-block constants and a slow density-reducing diagonal

All constants used for fixed `L` are finite original-model quantities. Their relevant costs have been exposed: `n_L=O(L^3)`, the uniform covariance floor and upper bound in BG5, conditional increment budgets `b<=C L^3R^(-3/2)` and `S<=C L^3`, residual-averaging squared budget `C L^5R^(-2)`, local-record radius `a_L=O(L)`, and mean-source site norm `C_(L,H)R^(-3/2)`. The remaining constants depend only on these quantities, the fixed finite profile norms and Gram matrix, the fixed source ball, and `beta_c`. They are not asserted to be bounded as `L` grows.

Nevertheless, for each fixed `L>=8`, the displayed experiment bound tends to zero for all sufficiently large integer `R`; no divisibility between `L` and `R` is needed. The block partition is fixed and complete blocks covering a source support are retained.

Choose any sequence `L_m>=8` tending to infinity. For each `m`, select a threshold `R_m`, increasing strictly in `m`, such that for every integer `R>=R_m`, the fixed-`L_m` experiment error is at most `1/m`, and `L_m/R<=1/m`. Such thresholds exist by BG1--BG2. Define `L_R=L_m` on `R_m<=R<R_(m+1)`. Then

\[
 L_R\to\infty,\qquad L_R/R\to0,\qquad
 \Delta(\mathcal E_R^{\rm Ising},\mathcal E_{L_R,R}^{\rm block})\to0,
 \qquad
 \text{retained-spin density}={6L_R^2-12L_R+8\over L_R^3}\to0,
 \quad
 \text{Gaussian component density}={3\over L_R^3}\to0.
\tag{BG29}
\]

This diagonal is for the fixed finite source family and source set. It does not claim uniformity over all Schwartz profiles or an increasing-dimensional source family. Its rate depends on the original finite-boundary magnetization modulus and the paid fixed-block constants; no computable rate or numerical access to `beta_c` is asserted.

The construction uses the original conditional block kernels at each chosen `L`. It is a sequence of increasingly sparse local representations of the physical experiment, not a proof that the current retained action and readouts can be recursively recoded into the next one with a controlled interaction norm. Choosing nested block sizes alone would not supply that missing closure.

## 10. Scope and input record

The substantive gain is that three fixed directional Gaussian coordinates per block suffice once the exact conditional mean is retained. A full `O(L^3)` edge dictionary is unnecessary for the residual: its profile averaging is now paid **inside the original conditional source kernel**. The strong boundary action survives exactly, while its spin density and the Gaussian-coordinate density can both vanish on the slow diagonal.

No thermal exponent, full-energy uniform Laplace bound, unbounded moment transfer, local inverse sampler, reflection positivity of the complete new model, uniform RG norm contraction, or original conformal limit is proved. The experiment comparison remains a statement with explicit source-independent randomization kernels and actual original variance normalizations.

Inputs used without unchanged-proof review are:

* [weak-source-local-concentration.md](weak-source-local-concentration.md), WL3--WL14 and WL24--WL28: source-uniform concentration of fixed-radius bounded records under small complete local perturbations. The dependence on the new fixed block radius and source norm is paid in BG18--BG19.
* [independent-gaussian-source-experiment.md](independent-gaussian-source-experiment.md), IG21--IG23 and IG27--IG29: the finite-dimensional relative Gaussian covariance comparison and exact source sufficiency/posterior maps. BG21 uses the same proved comparison with its new block covariance and Gram bound.
* [conditional-gaussian-source-experiment.md](conditional-gaussian-source-experiment.md), CG10--CG24: two-noise Gaussian smoothing and the source-independent observation/posterior inverse. Section 6 proves the extra bounded-vector hypotheses needed to extend the Bernoulli-increment argument to whole independent interiors.
* [thermal-conditional-reconstruction.md](thermal-conditional-reconstruction.md), TR22--TR23, and [gaussian-field-equivalence.md](gaussian-field-equivalence.md), FE20: the original signed thermal variance floor and the magnetic variance lower bound.

BG3--BG15, the fixed-block covariance and source-locality payments in BG16--BG19, the universal three-mark edge dictionary BG23--BG27, and the paid slow diagonal BG29 are the new derivations in this note.
