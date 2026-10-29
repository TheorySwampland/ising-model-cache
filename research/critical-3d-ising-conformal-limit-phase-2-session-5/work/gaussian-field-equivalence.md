# Gaussian block coordinates and the original distribution field

Date: 2026-10-28 (America/Los_Angeles). Session-5 continuation from `main@53cf77c3a579a643986171e287003d2462717fa8`. The complete unit entry was reread. This note gives author derivations; it does not claim a critical exponent, a unique scaling limit, or a conformal fixed point.

## 1. The field-level statement

The one-real-coordinate Gaussian transform in [collective-channel-curvature.md](collective-channel-curvature.md) has an exact scale composition, developed in [gaussian-block-renormalization.md](gaussian-block-renormalization.md). Here it is compared directly with the original spin distribution field, including Schwartz test functions, a common distribution topology, and mixed moments.

Write

\[
B_{L,z}=Lz+\{0,\ldots,L-1\}^3,\qquad
M_{L,z}=\sum_{x\in B_{L,z}}\sigma_x,\qquad
V(L)=E M_{L,0}^2,\quad s_L=\sqrt{V(L)}.
\tag{FE1}
\]

All expectations of spins use the exact prescribed free critical nearest-neighbor state. Let `Z_z` be independent standard Gaussians, independent of the spins, and set

\[
Y_{L,z}=M_{L,z}/s_L+\tau Z_z,\qquad
c_{L,z}=Lz+\tfrac{L-1}{2}(1,1,1).
\tag{FE2}
\]

First take integers `R,L` with `L|R` and `1<=L<=R`. Define the actual-variance fields

\[
\Xi_R(f)=s_R^{-1}\sum_x\sigma_x f(x/R),\qquad
\widetilde\Xi_{R,L,\tau}(f)
 =\frac{s_L}{s_R}\sum_zY_{L,z}f(c_{L,z}/R).
\tag{FE3}
\]

For every `p>=1`, a fixed Schwartz seminorm `p_N,1` and a constant independent of `R,L,tau` give

\[
\boxed{\quad
\|\widetilde\Xi_{R,L,\tau}(f)-\Xi_R(f)\|_{L^p}
 \le C_{p,N}p_{N,1}(f)
 \left[\frac LR+\sqrt{\kappa_{R,L,\tau}}\right],
\quad}
\tag{FE4}
\]

where

\[
\kappa_{R,L,\tau}
 =\tau^2\left(\frac RL\right)^3\frac{V(L)}{V(R)}.
\tag{FE5}
\]

If `L/R -> 0` and `kappa -> 0`, the difference tends to zero in a fixed negative Hermite-Sobolev space, hence in `S'(R^3)`, and in every `L^p` test pairing. All subsequential field laws and all Schwartz mixed-moment limits agree. If instead `kappa -> kappa_0<infinity`, the observation adds exactly an independent white-noise field of covariance `kappa_0 int f g` in any joint subsequential limit. This distinction is a distributional contact term, not an uncontrolled action correction.

There is also an unconditional comparison in the **fixed pure-power normalization of the original problem**. For any fixed `Delta in (1/2,1)` and `c>0`, any real mesh `a down to 0`, and integer `L=L(a)`, define

\[
\begin{split}
\Phi_a(f)&=c a^{3-\Delta}\sum_x\sigma_x f(ax),\\
\widetilde\Phi_{a,L,\tau}(f)
 &=c a^{3-\Delta}s_L\sum_zY_{L,z}f(a c_{L,z}).
\end{split}
\tag{FE6}
\]

The sufficient window

\[
(1+\tau(a)^2)a^{3-2\Delta}L(a)^2\longrightarrow0
\tag{FE7}
\]

makes their difference tend to zero in the same senses. Consequently, if either family has a full `S'` law limit and all Schwartz mixed-moment limits, the other has the same limits. No existence or uniqueness of those limits is assumed in deriving the error bound.

## 2. An original-model signed-source estimate

This step uses Ding--Song--Sun Corollary 1.3 only on the original ferromagnetic Ising graph. It never applies that theorem to a Gaussian-conditioned block posterior.

For finitely supported real `w`, let `S_w=sum_x w_x sigma_x`. In a finite free graph, write `F(t)=log E exp(t S_w)`. FKG gives nonnegative covariances at every real field, and DSS bounds each of them by its zero-field value. Thus

\[
0\le F''(t)
 =\sum_{x,y}w_xw_y\operatorname{Cov}_{tw}(\sigma_x,\sigma_y)
 \le\sum_{x,y}|w_xw_y|G(x-y)=:\mathcal V(|w|).
\tag{FE8}
\]

The last expression uses the infinite-volume critical covariance, which dominates the finite free covariance. Since `F(0)=F'(0)=0`, integration and then the finite-volume limit give

\[
E e^{tS_w}\le e^{t^2\mathcal V(|w|)/2},\qquad
\|S_w\|_{L^p}\le C_p\mathcal V(|w|)^{1/2}.
\tag{FE9}
\]

For example one can take
`C_p=[2^(1+p/2) Gamma(1+p/2)]^(1/p)` from the two-sided Gaussian tail estimate. Absolutely summable sources follow by truncation; their spin sums converge absolutely at every fixed lattice mesh. This proof needs no signed-source version of GHS and no property of the retained posterior.

## 3. A scale-uniform tiling bound at actual variance normalization

Use, for a fixed integer `N>3`,

\[
p_{N,1}(f)=\sup_{u\in\mathbb R^3}
 (1+|u|_\infty)^N\bigl(|f(u)|+|\nabla f(u)|\bigr).
\tag{FE10}
\]

Partition the original lattice into `R`-cubes. For a real source `w`, let `a_u=sup_(x in B_(R,u)) |w_x|`. Positivity of `G`, translation invariance, and the `L^2` triangle inequality imply

\[
\mathcal V(|w|)^{1/2}
\le\sum_u
 \left[E\left(\sum_{x\in B_{R,u}}|w_x|\sigma_x\right)^2\right]^{1/2}
\le s_R\sum_u a_u.
\tag{FE11}
\]

The inequalities first hold for finite sums and then for the summable majorants below. This does not replace different cubes by independent variables; their actual cross-covariances are included in the triangle inequality.

For `w_x=f(x/R)`, summing the decaying cube suprema gives

\[
\mathcal V(|f(\cdot/R)|)\le C_N p_{N,1}(f)^2 V(R),
\qquad
\|\Xi_R(f)\|_{L^p}\le C_{p,N}p_{N,1}(f).
\tag{FE12}
\]

For `x in B_(L,z)`, the mean-value theorem, `L/R<=1`, and the same summable envelope give

\[
\left|f(c_{L,z}/R)-f(x/R)\right|
 \le C_N p_{N,1}(f)\frac LR(1+|x|_\infty/R)^{-N}.
\tag{FE13}
\]

Apply FE11 and FE9 to this signed source. The exact signal part

\[
\Xi_{R,L}^{\rm step}(f)
 =s_R^{-1}\sum_z M_{L,z} f(c_{L,z}/R)
\]

therefore satisfies

\[
\boxed{
\|\Xi_{R,L}^{\rm step}(f)-\Xi_R(f)\|_{L^p}
 \le C_{p,N}p_{N,1}(f)L/R.}
\tag{FE14}
\]

This error estimate does not use a guessed critical exponent, the pointwise infrared estimate, or a source-dependent decoder. It follows from the actual covariance and the chosen normalization.

## 4. The exact Gaussian remainder and its white-noise limit

The difference between the observed field and its signal is

\[
\mathcal Z_{R,L,\tau}(f)
 =\tau\frac{s_L}{s_R}\sum_z Z_z f(c_{L,z}/R).
\tag{FE15}
\]

It is independent of the complete spin field. A lattice Riemann-sum bound gives

\[
E\mathcal Z_{R,L,\tau}(f)^2
\le C_N p_{N,1}(f)^2\kappa_{R,L,\tau}.
\tag{FE16}
\]

All its `L^p` bounds follow from its exact Gaussian law. FE14 and FE16 prove FE4. More precisely, if `h=L/R -> 0`, then

\[
E\mathcal Z_{R,L,\tau}(f)\mathcal Z_{R,L,\tau}(g)
 =\kappa_{R,L,\tau}\,
 h^3\sum_z f(c_{L,z}/R)g(c_{L,z}/R).
\tag{FE17}
\]

The Riemann sum tends to `int f g`. If `kappa -> kappa_0<infinity`, the noise converges in `S'` and in all Schwartz mixed moments to `sqrt(kappa_0) W`, where `W` is standard white noise. Its independence of the spin field passes to any joint limit by factorization of characteristic functionals. Thus, along every subsequence on which `Xi_R` converges,

\[
\widetilde\Xi_{R,L,\tau}
 \Longrightarrow\Xi+\sqrt{\kappa_0}\,W.
\tag{FE18}
\]

If `kappa_0=0`, this is exactly the same field. If it is positive, its two-point distribution gains `kappa_0 delta(x-y)`. Higher connected cumulants are unchanged by the independent Gaussian addition. One must not identify the entire laws merely because their separated-point two-point functions agree.

The coefficient in FE5 is also the cumulative old-noise fraction in the exact Gaussian block flow. For `R=b^nL`,

\[
\kappa_{R,L,\tau}/\tau^2
 =\prod_{j=0}^{n-1}
 \frac{b^3V(b^jL)}{V(b^{j+1}L)}\le1.
\tag{FE19}
\]

The inequality is the actual positive-covariance block variance inequality. It does not imply convergence to zero for every arbitrary two-scale diagonal. The established critical bounds

\[
cR^{13/3}\le V(R)\le CR^5
\tag{FE20}
\]

give the explicit sufficient window

\[
\kappa_{R,L,\tau}\le C\tau^2 L^2/R^{4/3}.
\tag{FE21}
\]

The upper bound is the pointwise infrared shell sum. The lower bound and its precise original-model sources are recorded in the companion Gaussian block-flow note; it is the previously established `chi_R >= c R^(4/3)` consequence of the Duminil-Copin--Panis inequality and MMS, not an assumed exponent. In particular, `L/R -> 0` and `tau L=o(R^(2/3))` suffice. For a fixed positive noise level, `L=o(R^(2/3))` is sufficient. These are sufficient windows, not optimal crossover assertions.

## 5. A common topology and all mixed moments

Each lattice field above is almost surely tempered. The spin coefficients are bounded at a fixed scale. Independent Gaussian coefficients have at most polynomial growth almost surely, by a Gaussian tail bound and Borel--Cantelli; a countable family of integer block scales can be coupled simultaneously with the same original spin field.

Here is a direct way to turn the test bounds into a common distribution topology. Let `h_k`, `k in N^3`, be the tensor Hermite basis, and let `lambda_k=1+|k|`. The creation/annihilation identities and ordinary Sobolev embedding imply, for the fixed seminorm in FE10, finite `C,K` such that

\[
p_{N,1}(h_k)^2\le C\lambda_k^K.
\tag{FE22}
\]

For completeness, multiplication by a coordinate and differentiation each send a Hermite function to two adjacent functions with coefficients bounded by a constant times `lambda_k^(1/2)`. Repeating these identities controls every fixed weighted `L^2` derivative. An `H^2(R^3)` embedding applied to weighted first derivatives controls FE10, with a larger finite power `K`. No bound uniform in the order of the Schwartz seminorm is needed.

Choose an integer `m` with `2m>K+3` and define

\[
\|u\|_{-m}^2=\sum_{k\in\mathbb N^3}
 \lambda_k^{-2m}|u(h_k)|^2.
\tag{FE23}
\]

The number of multi-indices with `|k|=n` grows quadratically. Thus FE4 at `p=2` yields

\[
E\|\widetilde\Xi_{R,L,\tau}-\Xi_R\|_{-m}^2
 \le C\bigl[(L/R)^2+\kappa_{R,L,\tau}\bigr].
\tag{FE24}
\]

The continuous embedding of this Hilbert space into `S'` proves the stated distributional approximation. FE12 also bounds `E||Xi_R||_(-m)^2` uniformly. Taking a slightly weaker norm makes the Hermite-weight embedding compact, so the actual-variance fields are tight there. FE12 supplies uniform integrability of every finite product of Schwartz pairings. Hence every subsequential law limit has all corresponding mixed-moment limits.

This auxiliary tightness argument is the standard consequence of uniform field moment bounds, not a claimed new construction of a conformal field. It only uses the varying normalization `s_R`. A nonnegative smooth compactly supported test which is at least one on `[0,1]^3` has

\[
E\Xi_R(f)^2\ge1
\tag{FE25}
\]

by positivity of `G`; its uniformly bounded fourth moment prevents the variance from disappearing in a subsequential limit. Thus the varying-normalization subsequences are nonzero, but they need not be non-Gaussian, unique, or scale covariant.

If `L/R -> 0` and `kappa -> 0`, FE4 and Holder's inequality give, for every fixed list of Schwartz tests,

\[
E\prod_{i=1}^n\widetilde\Xi_{R,L,\tau}(f_i)
 -E\prod_{i=1}^n\Xi_R(f_i)\longrightarrow0.
\tag{FE26}
\]

The uniform moment bounds FE12 and FE4 justify expanding the product difference one factor at a time. For a fixed test with variance uniformly bounded below, the same estimates give

\[
\left|
\frac{3(E\widetilde\Xi(f)^2)^2-E\widetilde\Xi(f)^4}
     {(E\widetilde\Xi(f)^2)^2}
-\frac{3(E\Xi(f)^2)^2-E\Xi(f)^4}{(E\Xi(f)^2)^2}
\right|
\le C_f\left[L/R+\sqrt\kappa\right]
\tag{FE27}
\]

once the bracket is small. This transfers an existing nonzero fourth-defect lower bound; it does not supply one for the critical sequence.

## 6. Fixed pure-power normalization and every real mesh

Return to FE6. We prove an absolute error bound without assuming that the original fixed-power family is tight. Enlarge the infrared constant to include the diagonal:

\[
0\le G(x-y)\le C/(1+|x-y|_\infty).
\tag{FE28}
\]

For `a<=1` and `N>3`, let `u_x=(1+|ax|_infinity)^(-N)`. Then

\[
\sum_{x,y}u_xu_yG(x-y)\le C_N a^{-5}.
\tag{FE29}
\]

One elementary proof splits, for each `x`, the inner sum at distance `a^(-1)`. Inside that distance, bound `u_y<=1` and sum the three-dimensional shells of `(1+distance)^(-1)`, giving `C a^(-2)`. Outside, use `G<=Ca` and `sum_y u_y<=C_N a^(-3)`, again giving `C_N a^(-2)`. Finally sum `u_x`.

If `aL<=1`, the block-sampling error has absolute coefficients bounded by `C p_(N,1)(f) aL u_x`. FE9 and FE29 show

\[
\|c a^{3-\Delta}\sum_x\sigma_x
 [f(a c_{L,z(x)})-f(ax)]\|_{L^p}
 \le C_{p,N,c}p_{N,1}(f)a^{(3-2\Delta)/2}L.
\tag{FE30}
\]

For the independent noise, `V(L)<=CL^5` and a lattice sum with spacing `aL` give

\[
\begin{split}
\operatorname{Var}\left(c a^{3-\Delta}s_L\tau
                  \sum_z Z_z f(a c_{L,z})\right)
&\le C_{N,c}p_{N,1}(f)^2
      \tau^2 a^{3-2\Delta}\frac{V(L)}{L^3}\\
&\le C_{N,c}p_{N,1}(f)^2
      \tau^2 a^{3-2\Delta}L^2.
\end{split}
\tag{FE31}
\]

Combining the estimates yields

\[
\boxed{
\|\widetilde\Phi_{a,L,\tau}(f)-\Phi_a(f)\|_{L^p}
\le C_{p,N,c}p_{N,1}(f)
\sqrt{1+\tau^2}\,a^{(3-2\Delta)/2}L.}
\tag{FE32}
\]

The Hermite argument gives the corresponding mean-square bound in a fixed negative Hilbert norm. FE7 also forces `aL -> 0` for `Delta>1/2`, so the condition used in FE30 is eventually automatic. Every estimate holds for real `a`, without rounding the mesh to a discrete RG subsequence.

For the moment-equivalence assertion in Section 1, suppose either fixed-power family has all Schwartz mixed moments converging to finite limits. Its arbitrarily high even test moments are then bounded. FE32 and the triangle inequality give the same bounds for the other family. Holder and the product telescoping argument prove equality of every mixed-moment limit. Without such moment boundedness, FE32 alone must not be multiplied by other potentially divergent fields and called an absolute mixed-moment comparison.

A window can be chosen without knowing `Delta`: powers `L(a)=O(a^(-gamma))` and `tau(a)=O(a^(-rho))` with `gamma,rho>=0` and `gamma+rho<1/2` satisfy FE7 for every exponent in the problem's prescribed interval. One may round `L(a)` to powers of the fixed blocking factor, so this comparison is compatible with the exact discrete Gaussian RG while the original mesh remains arbitrary real.

The normalization obligation has not disappeared. Writing `ell=aL`, the coefficient in FE6 is

\[
c a^{3-\Delta}s_L
 =c\,\ell^{3-\Delta}\frac{s_L}{L^{3-\Delta}}.
\tag{FE33}
\]

The ratio on the right is an actual variance amplitude; its convergence to a finite nonzero constant is not proved here. Nor does fixed-window smooth compactness of the `Y_L` density control the growing number of blocks sampled by a fixed physical Schwartz test.

## 7. Reflection positivity that the exact channel preserves

At every finite block size, the output law is reflection positive across a coarse bond plane. For example `z_1 -> 1-z_1` corresponds to the original reflection `x_1 -> 2L-1-x_1`. Every observed block lies entirely in one original half-space. If `F` is a bounded cylinder function of output variables on the positive side, integrate only its independent channel noises and obtain

\[
F^\sharp(\sigma_+)=E_Z[F(Y_+)\mid\sigma_+].
\tag{FE34}
\]

Independence of noises on the two sides and reflection equivariance give

\[
E[\overline{F(Y)}F(\vartheta Y)]
 =E_\mu[\overline{F^\sharp(\sigma)}F^\sharp(\vartheta\sigma)]
 \ge0.
\tag{FE35}
\]

For clarity, original bond reflection positivity follows in symmetric finite free boxes by expanding each crossing bond as
`exp(beta sigma_i sigma_(theta i))=cosh(beta)[1+tanh(beta) sigma_i sigma_(theta i)]`.
The expansion of the reflection form is a sum of absolute squares with nonnegative coefficients. The infinite-volume free-state limit preserves the inequality for bounded cylinders. This proves FE35 without using ferromagnetism of the conditioned posterior. The same argument works for each independent equivariant block channel in the exact Gaussian flow.

This is a specific lattice reflection-positivity statement. It does not assert reflection positivity for a coarse block straddling a chosen cut, emerging continuous rotations, clustering estimates, full OS reconstruction, or special conformal covariance. Those remain obligations of the original problem.

## 8. Research consequence and sources

The Gaussian coordinate is now linked to the actual distribution field by explicit two-scale bounds. Actual-variance normalization gives a broad quantitative comparison and a precise noise-contact coefficient; the original fixed-power normalization has the unconditional real-mesh window FE7. The nonlinear response is not replaced by an independent Gaussian approximation. The exact block flow can therefore be studied as a candidate action dynamics while retaining a rigorous route back to original-field statements.

The unsolved issue is spatial and critical control of that dynamics. The nearby [spatial-information-localization.md](spatial-information-localization.md) addresses complete conditional-density approximations in a weaker information norm. None of these statements supplies the critical action spectrum, the variance amplitude in FE33, full-sequence uniqueness, or a positive macroscopic non-Gaussian deficit.

* Ding, Song and Sun, [A New Correlation Inequality for Ising models with external fields](https://arxiv.org/html/2107.09243v3), Corollary 1.3. The primary theorem was read at the scope used in FE8; it applies to the original ferromagnetic graph with arbitrary real fields.
* Duminil-Copin and Panis, [New lower bounds for the (near) critical Ising and phi-four models' two-point functions](https://arxiv.org/html/2404.05700v2), equation (1.6), for FE28. Its original-model lower-growth consequence used in FE20 is specified and derived from the cited repository input in [gaussian-block-renormalization.md](gaussian-block-renormalization.md).
* [collective-channel-curvature.md](collective-channel-curvature.md), PC12--PC41, for the exact Gaussian observation, complete finite-window action and the distinction between output smoothing and posterior ferromagnetism.
* The tiling estimates, two-scale field errors, contact-noise identification, common Hilbert topology, and fixed-power comparison are derived explicitly above. The elementary compactness and reflection arguments are included for scope and are not claimed as literature novelties.
