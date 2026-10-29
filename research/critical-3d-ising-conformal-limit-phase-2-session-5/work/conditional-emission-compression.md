# Compressing boundary information for complete Gaussian source kernels

Date: 2026-10-28 (America/Los_Angeles). Session-5 continuation from published unit commit `64f94979ed2fff7b8623f0e20c02447b33f4c6db`, reading current `main@82d9df67e7ada7d8c56190158f78e12aea6f51d0`. Author derivation for integration into the unit. The root guide and the complete unit entry were read; `AGENTS2.md` was not read.

## 1. Result and its scope

There is a constructive subarea **expected-information** replacement of the raw boundary record when the decoder must reconstruct the complete conditional law of a Gaussian-smoothed block magnetization, together with a compact interval of natural magnetic sources. The record is fixed before the source is chosen. It controls the relative conditional source normalizer and both directions of relative entropy for the conditional output kernel. It therefore composes over every block in a physical window without substituting an independent boundary prior.

For physical block side `L`, choose conditional error `epsilon=L^{-3}` and retain exceptional boundaries exactly. The resulting actual zero-source record entropy per block is

\[
H(C_{L,z})=O(L^{3/2}\log^2 L).
\tag{SC1}
\]

For `N` blocks and every source vector with bounded coordinates, the full normalized source joint law, including the boundary or its compressed record, has symmetric relative-entropy error at most `6 N epsilon`. For an `R`-window, this tends to zero when `L >> R^{1/2}`. At fixed Gaussian observation noise, this overlaps the field-equivalence window from [gaussian-field-equivalence.md](gaussian-field-equivalence.md):

\[
\boxed{\qquad R^{1/2}\ll L\ll R^{2/3}.\qquad}
\tag{SC2}
\]

An explicit coupling also preserves every fixed mixed polynomial of the normalized macroscopic output coordinates, including after a bounded finite-dimensional natural physical tilt. This conclusion is proved by moment estimates; it is not inferred from small relative entropy.

A second useful choice is `epsilon=L^{-2}`: it lowers the record entropy to `O(L log^2 L)` per block in the narrower window `R^{3/5}<<L<<R^{2/3}`. The balanced family and total-window information budget are given in SC70--SC73. The complete source error is also small in the Gaussian-corrected Hellinger metric of GT and is nonincreasing through the exact Gaussian block flow; SC74--SC76 state that interface.

The retained zero-source **joint law of all compressed records remains the exact original law**. Its complete interaction has not been bounded or localized. The total record alphabet still includes rare raw boundaries and therefore has area-size worst-case logarithm. The result does not reconstruct the microscopic spin kernel, does not contradict [boundary-information-barrier.md](boundary-information-barrier.md), and does not replace the physical temperature sheet in [physical-parameter-fibers.md](physical-parameter-fibers.md). The physical sources here are finitely many magnetic test profiles.

## 2. Actual original-model decomposition

Let `mu` be the prescribed free critical nearest-neighbor state. Partition the lattice into disjoint `L`-cubes `B_i`, with `L>=2`. Let `xi_i` be the spins on the inner vertex boundary of `B_i`, and let `xi=(xi_i)_{i in I}` for a finite collection `I` of `N` blocks. Each boundary belongs to its own block. Its number of spins is

\[
a_L=L^3-(L-2)^3=6L^2-12L+8.
\tag{SC3}
\]

Write

\[
M_i=\sum_{x\in B_i}\sigma_x,\qquad
v_L=\sqrt{V(L)},\qquad V(L)=E_\mu M_i^2,
\qquad X_i=M_i/v_L.
\tag{SC4}
\]

The complete block sum includes its own boundary spins. Given all the raw records `xi`, the block interiors, and hence the variables `X_i`, are independent. Their conditional distributions

\[
p_{\xi_i}=\mathcal L_\mu(X_i\mid\xi_i)
\tag{SC5}
\]

depend only on their own boundary. This is the exact nearest-neighbor Markov property. It does not assert that the boundary records are independent. Let `mu_xi` denote their actual joint marginal.

Fix Gaussian noise standard deviation `omega>0` and let

\[
Y_i=X_i+\omega Z_i,
\tag{SC6}
\]

where the `Z_i` are independent standard normals, independent of the spins. For a natural source applied **before** the observation, define

\[
\begin{split}
u_\xi(h,y)&=\int e^{hx}\varphi_\omega(y-x)p_\xi(dx),\\
m_\xi(h)&=\int e^{hx}p_\xi(dx),\\
q_{\xi,h}(dy)&=m_\xi(h)^{-1}u_\xi(h,y)dy.
\end{split}
\tag{SC7}
\]

For `h=(h_i)`, the original physical source is `S_h=sum_i h_i X_i`; the actual joint law of raw boundaries and outputs is

\[
P_h(d\xi,dy)
 =\frac{\mu_\xi(d\xi)\prod_{i\in I}u_{\xi_i}(h_i,y_i)}{Z_h}\,dy,
\qquad
Z_h=E_{\mu_\xi}\prod_i m_{\xi_i}(h_i)=E_\mu e^{S_h}.
\tag{SC8}
\]

In particular, the raw-boundary marginal under this source is tilted by the product of the conditional normalizers. It does not remain equal to `mu_xi` when `h!=0`.

## 3. One original-model tail budget

The original signed-source inequality FE8--FE9, obtained from Ding--Song--Sun Corollary 1.3 on the original ferromagnetic graph, gives

\[
E_\mu e^{tX_i}\le e^{t^2/2},\qquad t\in\mathbb R.
\tag{SC9}
\]

For this single nonnegative block profile the same estimate also follows from GHS. No such inequality is asserted after conditioning on a Gaussian observation or after replacing the boundary law. Set `c=1/8`. Integrating SC9 against an independent standard Gaussian gives

\[
E_\mu e^{cX_i^2}\le(1-2c)^{-1/2}=2/\sqrt3=:C_0.
\tag{SC10}
\]

For each raw boundary define the conditional exponential-square budget

\[
K(\xi)=E[e^{cX^2}\mid\xi].
\tag{SC11}
\]

Fix a threshold `K>=2`. Call a record good when `K(xi)<=K`, and otherwise bad. The actual zero-source probability of a bad record is at most `C_0/K`. For every good record, Jensen gives

\[
E[X^2\mid\xi]\le c^{-1}\log K=:b_K^2,
\qquad |E[X\mid\xi]|\le b_K.
\tag{SC12}
\]

Consequently, uniformly for `|h|<=H`,

\[
m_\xi(h)\ge e^{-H b_K}.
\tag{SC13}
\]

This lower bound is why the conditional source errors below are relative errors. An absolute approximation to `m_xi(h)` would not suffice.

For every fixed nonnegative integer `p`, put

\[
A_p=A_p(c,H)=\sup_{r\ge0}(1+r)^p e^{Hr-cr^2/2}<\infty.
\tag{SC14}
\]

For a good record and cutoff `B`,

\[
\begin{split}
E[(1+|X|)^p e^{H|X|}{\bf1}_{|X|>B}\mid\xi]
 &\le A_p K e^{-cB^2/2},\\
\frac{E[(1+|X|)^p e^{H|X|}{\bf1}_{|X|>B}\mid\xi]}{m_\xi(h)}
 &\le A_p K e^{H b_K}e^{-cB^2/2}.
\end{split}
\tag{SC15}
\]

The proof is the pointwise bound
`(1+|x|)^p e^{H|x|} <= A_p e^{cx^2/2}` followed, on the tail, by `e^{cx^2/2} <= e^{-cB^2/2}e^{cx^2}`. This also supplies every fixed higher tail moment used later.

## 4. A finite good-record decoder

Fix `0<epsilon<=1/4`, `H>=0`, and `omega>0`. Define

\[
D_H=4+2H+H^2/4,\qquad
\Gamma=64(1+D_H)(1+\omega^{-2}).
\tag{SC16}
\]

Choose `B>=max(1,b_K,sqrt(4/c))` large enough that

\[
(1+B^2)A_2K e^{H b_K}e^{-cB^2/2}\le\epsilon/\Gamma.
\tag{SC17}
\]

For example one can take the smallest such `B` in the stated half-line; the left side is decreasing there. Its size obeys

\[
B^2\le C_{H,\omega}\log(eK/\epsilon).
\tag{SC18}
\]

Indeed, `b_K^2=c^{-1}log K`, `H b_K<=C_H+(1/2)log K`, and the extra `log(1+B^2)` can be absorbed in `(c/4)B^2`. Define

\[
\lambda=\frac{\epsilon}{\Gamma(1+B^2)},\qquad
\Delta=\sqrt\lambda,\qquad
\delta=\lambda,\qquad
\eta=\lambda e^{-2(H+1)B}.
\tag{SC19}
\]

Partition `[-B,B]` into intervals `I_1,...,I_{M-1}` of length at most `Delta`; the last bin `I_*` is its complement. Thus

\[
M\le2+2B/\sqrt\lambda.
\tag{SC20}
\]

For a good boundary, let `p_k=p_xi(I_k)`. In every regular bin with positive mass, form its conditional mean

\[
c_k=E[X\mid\xi,X\in I_k].
\tag{SC21}
\]

Choose `z_k` from a fixed finite `delta`-net inside that bin with `|z_k-c_k|<=delta`. Empty bins use a canonical point; the tail representative is `z_*=0`. There are at most `2+Delta/delta` available representatives in a regular bin.

Round all bin probabilities upward at resolution `eta/M`:

\[
r_k=\frac\eta M\left\lceil\frac{Mp_k}{\eta}\right\rceil,
\quad T=\sum_k r_k\in[1,1+\eta],
\quad \bar p_k=r_k/T.
\tag{SC22}
\]

In particular,

\[
\bar p_k\ge p_k/(1+\eta),\qquad
\sum_k|\bar p_k-p_k|\le2\eta.
\tag{SC23}
\]

The good code `C(xi)` is the finite array of the rounded probability integers and representative indices, together with a good flag. Its decoder is

\[
\begin{split}
\widehat p_C&=\sum_k\bar p_k\delta_{z_k},\\
\widehat u_C(h,y)&=\sum_k\bar p_k e^{hz_k}\varphi_\omega(y-z_k),\\
\widehat m_C(h)&=\sum_k\bar p_k e^{hz_k},\qquad
\widehat q_{C,h}(dy)=\widehat u_C(h,y)dy/\widehat m_C(h).
\end{split}
\tag{SC24}
\]

For a bad record, `C(xi)` consists of a bad flag and the complete raw boundary `xi`. Set `widehat p_C=p_xi`, `widehat u_C=u_xi`, and `widehat m_C=m_xi` for every source. Thus no bad-probability term enters the kernel error. This is a finite construction at every `L`. Computing the conditional probabilities by finite spin summation is constructive; no claim of computational efficiency is made.

## 5. Relative normalizers and both conditional relative entropies

### 5.1. Conditional mean matching makes the regular-bin source error quadratic

For a regular bin, the conditional variable `X-c_k` has mean zero and range length at most `Delta`. Jensen and the bounded-variable exponential estimate give

\[
1\le E[e^{h(X-c_k)}\mid\xi,I_k]\le e^{h^2\Delta^2/8}.
\tag{SC25}
\]

The upper estimate follows, for completeness, by twice differentiating the log moment-generating function: its second derivative is a variance of a variable in an interval of length `Delta`, bounded by `Delta^2/4`; the value and first derivative at zero vanish. Therefore, with

\[
r=H\delta+H^2\Delta^2/8=(H+H^2/8)\lambda,
\tag{SC26}
\]

the regular-bin exact source weight `alpha_k=int_{I_k}e^{hx}p_xi(dx)` and its unrounded representative weight `beta_k=p_k e^{hz_k}` have ratio between `e^{-r}` and `e^r`. This is a relative estimate for each bin even when its mass is tiny.

Let `alpha_*` be the exact tail source weight and `beta_*=p_*`. Put `gamma_k=bar p_k e^{hz_k}`. With

\[
\zeta=A_2K e^{H b_K}e^{-cB^2/2}\le\lambda,
\tag{SC27}
\]

SC15 controls the exact tail, the tail probability, and its source-weighted second moment after division by the true normalizer. SC23 and `B>=b_K` give

\[
\begin{split}
d&:=\frac{\sum_k|\alpha_k-\gamma_k|}{m_\xi(h)}\\
&\le(e^r-1)+2\zeta+2\eta e^{H(B+b_K)}\\
&\le(e^r-1)+2\zeta+2\eta e^{2HB}
\le D_H\lambda\le\tfrac12.
\end{split}
\tag{SC28}
\]

Here `r<=1`, `e^r-1<=2r`, and `eta e^{2HB}<=lambda`. In particular,

\[
\left|\log\frac{\widehat m_C(h)}{m_\xi(h)}\right|
\le2D_H\lambda\le\epsilon.
\tag{SC29}
\]

This is uniform over every raw boundary because the bad branch is exact, and over the entire fixed interval `|h|<=H`.

### 5.2. The tail and redistributed mass are charged in squared transport cost

Let `p_{xi,h}(dx)=e^{hx}p_xi(dx)/m_xi(h)` be the true tilted latent law. Send every regular-bin point to `z_k` and every tail point to zero; call the image `pi_h`. The coupling just described has

\[
W_2(p_{\xi,h},\pi_h)^2
\le(\Delta+\delta)^2+\zeta\le5\lambda.
\tag{SC30}
\]

The image masses are `alpha_k/m_xi(h)`. The decoded tilted latent law
`widehat p_{C,h}=sum_k gamma_k delta_{z_k}/widehat m_C(h)` has total-variation distance at most `d` from this image. This follows by adding the error from normalizing the vector `gamma` to its unnormalized `ell^1` error in SC28. Since all representatives lie in `[-B,B]`, maximal coupling gives

\[
W_2(\pi_h,\widehat p_{C,h})^2\le4B^2d.
\tag{SC31}
\]

Combining the two transports,

\[
W_2(p_{\xi,h},\widehat p_{C,h})^2
\le10\lambda+8D_HB^2\lambda.
\tag{SC32}
\]

The `B^2` factor is essential: a small discrepancy of the source weights can move mass across the entire retained interval. It is why the resolution in SC19 is `Delta` of order `sqrt(epsilon)/B`, rather than merely `sqrt(epsilon)`.

For any probability laws `P,Q` with finite second moments,

\[
D(P*\gamma_\omega\Vert Q*\gamma_\omega),\quad
D(Q*\gamma_\omega\Vert P*\gamma_\omega)
\le\frac{W_2(P,Q)^2}{2\omega^2}.
\tag{SC33}
\]

To see this, use any coupling of latent means `(x,z)`, put Gaussian observations of respective means `x` and `z` over the same coupling, and apply data processing to their relative entropy. The conditional Gaussian relative entropy is `(x-z)^2/(2 omega^2)` in either direction. Taking the infimum over couplings proves SC33.

Consequently, SC16--SC19 and SC32 imply

\[
\boxed{
\begin{split}
\left|\log\frac{\widehat m_{C(\xi)}(h)}{m_\xi(h)}\right|&\le\epsilon,\\
D(q_{\xi,h}\Vert\widehat q_{C(\xi),h})&\le\epsilon,\\
D(\widehat q_{C(\xi),h}\Vert q_{\xi,h})&\le\epsilon,
\qquad |h|\le H.
\end{split}}
\tag{SC34}
\]

The code, its mixture parameters, and its zero-source latent decoder are independent of the particular `h`. The conditional natural-source output likelihood of this decoder is

\[
\widehat g_h(C,y)
 =\log\frac{\widehat u_C(h,y)}{\widehat u_C(0,y)}.
\tag{SC35}
\]

It generally is a nonlinear function of both `h` and `y`. Replacing it by an exponential tilt linear in `y` would give a different joint observation law. SC34 concerns the normalized natural source law in SC7, not such an output tilt.

## 6. The record cost is paid under the actual law

There are at most `(2+M/eta)^M` possible rounded probability arrays and at most `(2+Delta/delta)^M` possible representative arrays. Hence

\[
\begin{split}
\log N_{\rm good}
&\le M\left[\log(2+M/\eta)+\log(2+\Delta/\delta)\right]\\
&\le C_{H,\omega}\epsilon^{-1/2}\log^2(eK/\epsilon).
\end{split}
\tag{SC36}
\]

In the second inequality use `M=O(B^2 epsilon^{-1/2})`, the extra `B` from `eta^{-1}`, and SC18. Mean matching in SC25 is what permits the square-root accuracy cost rather than an inverse-accuracy bin count.

Split the actual record entropy according to its good/bad flag. Because a bad record contains at most `a_L` spins,

\[
\boxed{
H_\mu(C_i)
\le\log2+C_{H,\omega}\epsilon^{-1/2}\log^2(eK/\epsilon)
 +\frac{C_0}{K}a_L\log2.}
\tag{SC37}
\]

All entropies use natural logarithms. This also bounds average ideal coding length, up to the usual fixed coding overhead. It is an actual-law average, not a bound on the full alphabet or a pointwise code length.

Under a global physical tilt `S`, define the actual Laplace budget

\[
\mathcal A_S=\frac{E_\mu e^{2S}}{(E_\mu e^S)^2}.
\tag{SC38}
\]

Cauchy--Schwarz gives

\[
P_S(K(\xi_i)>K)\le\sqrt{\mathcal A_SC_0/K},
\tag{SC39}
\]

and therefore

\[
H_{P_S}(C_i)
\le\log2+C_{H,\omega}\epsilon^{-1/2}\log^2(eK/\epsilon)
 +a_L\log2\sqrt{\mathcal A_SC_0/K}.
\tag{SC40}
\]

No uniform bound on `mathcal A_S` is asserted for arbitrary vectors of `N` bounded block sources. The source-kernel estimate SC34 is uniform for those vectors; the entropy bound under their tilted laws has the explicit additional budget SC38. Bounded finitely many normalized macroscopic sources do have a uniform budget, as established in section 9.

## 7. Complete normalized source composition with the strong reference explicit

Use the actual raw-boundary prior to define the approximate joint law

\[
\widehat P_h(d\xi,dy)
 =\frac{\mu_\xi(d\xi)\prod_i\widehat u_{C(\xi_i)}(h_i,y_i)}{\widehat Z_h}\,dy,
\quad
\widehat Z_h=E_{\mu_\xi}\prod_i\widehat m_{C(\xi_i)}(h_i).
\tag{SC41}
\]

SC34 implies, pointwise before integrating over the interacting boundary prior,

\[
e^{-N\epsilon}\le\widehat Z_h/Z_h\le e^{N\epsilon}.
\tag{SC42}
\]

Let `nu_h` and `widehat nu_h` be the raw-boundary marginals in SC8 and SC41. Their normalized density ratio obeys

\[
\left|\log\frac{d\nu_h}{d\widehat\nu_h}(\xi)\right|
\le2N\epsilon.
\tag{SC43}
\]

Given the raw boundaries, each joint output law is a product. The entropy chain rule, SC34, and SC43 therefore give

\[
\boxed{
D(P_h\Vert\widehat P_h)\le3N\epsilon,\qquad
D(\widehat P_h\Vert P_h)\le3N\epsilon,
\quad |h_i|\le H.}
\tag{SC44}
\]

At zero source both raw-boundary marginals equal `mu_xi` exactly, so each relative entropy is at most `N epsilon`. Projection transfers SC44 to `(C,Y)` and to `Y` alone. It also controls every bounded nonlinear function of any collection of normalized output probes by data processing and Pinsker's inequality.

Here is the exact role of the compressed-record prior. Let `mu_C` be the pushforward of `mu_xi` under all the local record maps. Then SC41 becomes

\[
\widehat P_h(dc,dy)
 =\frac{\mu_C(dc)\prod_i\widehat u_{c_i}(h_i,y_i)}{\widehat Z_h}\,dy,
\qquad
\widehat\nu_h^C(dc)
 =\frac{\mu_C(dc)\prod_i\widehat m_{c_i}(h_i)}{\widehat Z_h}.
\tag{SC45}
\]

The corresponding actual sourced record prior is

\[
\nu_h^C(dc)
 =\frac{\mu_C(dc)}{Z_h}
 E_{\mu_\xi}\!\left[\prod_i m_{\xi_i}(h_i)\,\middle|\,C=c\right].
\tag{SC46}
\]

Thus the exact zero-source prior `mu_C` is retained once, while source-dependent conditional normalizers tilt it as they must. In general the conditional expectation in SC46 does not factor over blocks. Compressing the raw boundary can create conditional dependence between true outputs given only the code. SC44 already pays for that dependence; the proof never replaces the true code-conditioned law by a product without an error estimate.

An exact finite-window action for the approximant is

\[
-\log\mu_C(c)-\sum_i\log\widehat u_{c_i}(h_i,y_i)+\log\widehat Z_h,
\tag{SC47}
\]

on the support of `mu_C`. The first term is the remaining complete strong reference. No norm or locality property of it follows from SC37 or SC44.

## 8. A coupling for every fixed moment

Relative entropy by itself cannot transfer moments of large normalized source observables. The construction has extra information that does.

At zero source, use the same actual raw boundaries in the true and approximate laws. On a good record, draw `X` from `p_xi`, let `J` be its bin, and couple this bin index maximally with an index `widehat J` of probabilities `bar p`. Set `widehat X=z_{widehat J}`. On a bad record set `widehat X=X`. Given all raw boundaries, perform these couplings independently from block to block, and add the same Gaussian `omega Z_i` on the two sides. Thus

\[
Y_i-\widehat Y_i=X_i-\widehat X_i=:D_i.
\tag{SC48}
\]

On a good record, the within-bin discrepancy has `p`th moment at most
`(Delta+delta)^p+E[|X|^p 1_tail|xi]`; the additional discrepancy from the coupling of indices is at most `2B` and occurs with probability at most `eta`. SC15, SC19, and SC27 imply, for every fixed integer `p>=2`,

\[
E[|D_i|^p\mid\xi]\le C_{p,H,\omega}\lambda.
\tag{SC49}
\]

Indeed, `lambda^{p/2}<=lambda`, the tail bound is at most `(A_p/A_2)lambda`, and `B^p eta<=C_p lambda` because of the extra factor `e^{-2B}` in SC19. Bad records have zero discrepancy, so SC49 holds uniformly in the raw boundary.

The conditional mean is much smaller than the generic square root of this second-moment bound. On a good record, exact within-bin means, their rounding error, and SC23 give

\[
\begin{split}
|E[D_i\mid\xi]|
&\le\delta+E[|X_i|{\bf1}_{|X_i|>B}\mid\xi]+2\eta B\\
&\le C_{H,\omega}\lambda.
\end{split}
\tag{SC50}
\]

On a bad record the conditional mean discrepancy is zero, so the final bound in SC50 is uniform in the raw boundary.

For every deterministic coefficient vector `a` and even integer `p>=2`, conditional independence and centering therefore yield

\[
\boxed{
\left\|\sum_i a_i(Y_i-\widehat Y_i)\right\|_{L^p}
\le C_{p,H,\omega}\lambda^{1/p}\|a\|_2
 +C_{H,\omega}\lambda\|a\|_1.}
\tag{SC51}
\]

A direct proof expands the even moment of `sum_i a_i(D_i-E[D_i|xi])`. Every surviving index occurs at least twice. For each partition of its `p` factors into `r` distinct indices, SC49 bounds the product of conditional moments by `C_p lambda^r`; sums of coefficient powers of order at least two are at most the corresponding power of `||a||_2`. Since `lambda<=1`, the finitely many partitions give `C_p lambda ||a||_2^p`. The means are handled by SC50. Conditioning and then integrating proves SC51. Any desired fixed real moment is bounded by taking a larger even integer.

This proves preservation of all fixed mixed moments whenever the coefficients have bounded `ell^2` norm and `lambda ||a||_1 -> 0`. It is a coupling property of the actual encoded law, not a consequence of the entropy-density bound.

## 9. Finite normalized macroscopic sources and nonlinear probes

For clarity take a physical `R`-cube exactly tiled by `N=(R/L)^3` blocks. A fixed compact support covered by a bounded number of such cubes only changes constants by the original tiling estimate FE11. For the uniform moment and source comparisons in this section assume `N epsilon<=1`; in particular `lambda sqrt N<=1`. The full source-joint bounds of section 7 do not need this restriction. For bounded test profiles evaluated at block centers, let

\[
a_i^{(r)}=\frac{v_L}{v_R}f_r(c_i/R),\qquad
U_r=\sum_i a_i^{(r)}Y_i,
\qquad
\widehat U_r=\sum_i a_i^{(r)}\widehat Y_i.
\tag{SC52}
\]

Positivity of the original spin covariance implies `N V(L)<=V(R)`. Therefore

\[
\|a^{(r)}\|_2\le\|f_r\|_\infty,
\qquad
\|a^{(r)}\|_1\le\sqrt N\,\|f_r\|_\infty.
\tag{SC53}
\]

The original-law DSS source bound FE9 gives uniformly bounded moments of `U_r` of every fixed order; its independent Gaussian part has variance at most `omega^2 ||f_r||_infty^2`. SC51 supplies the corresponding uniform decoded moments and, for each even `p`,

\[
\|U_r-\widehat U_r\|_{L^p}
\le C_{p,f_r,H,\omega}
 \left(\lambda^{1/p}+\lambda\sqrt N\right).
\tag{SC54}
\]

Now fix finitely many physical source profiles `g_1,...,g_m` and a compact parameter set `mathcal T` of `t=(t_1,...,t_m)`. Put

\[
h_i(t)=\frac{v_L}{v_R}\sum_{r=1}^m t_r g_r(c_i/R),
\quad
S_t=\sum_i h_i(t)X_i,
\quad
\widehat S_t=\sum_i h_i(t)\widehat X_i.
\tag{SC55}
\]

Choose the code's interval `[-H,H]` to contain every `2h_i(t)`. It can be fixed independently of `R,L` because `v_L<=v_R` and `t` ranges over a compact set. If

\[
F_t=\sum_r|t_r|\,\|g_r\|_\infty,
\tag{SC56}
\]

then the original signed-source estimate gives

\[
E_\mu e^{qS_t}\le e^{q^2F_t^2/2},\qquad
E_\mu e^{S_t}\ge1,\qquad
\mathcal A_{S_t}\le e^{2F_t^2}.
\tag{SC57}
\]

The lower bound follows from Jensen and the zero original spin mean. Thus SC40 has a uniform actual-source entropy budget on this fixed finite-dimensional parameter set. This is the specific original-model Laplace budget; it does not extend to arbitrary collections of `N` order-one sources.

Under the zero-source coupling, the true and approximate natural sourced models are respectively obtained by weighting with `e^{S_t}` and `e^{widehat S_t}`. Their normalizers are exactly `Z_{h(t)}` and `widehat Z_{h(t)}`. SC42 at `2h(t)` shows

\[
E e^{2\widehat S_t}\le e^{N\epsilon}E e^{2S_t}.
\tag{SC58}
\]

Assume `N epsilon<=1`. Both sides therefore have uniform exponential moments on the compact parameter set, while SC51 gives

\[
\|S_t-\widehat S_t\|_{L^p}
\le C_p(\lambda^{1/p}+\lambda\sqrt N).
\tag{SC59}
\]

Let `F` be any fixed polynomial in the finite normalized macroscopic probe vector `U=(U_1,...,U_d)` from SC52, or more generally a continuously differentiable function of that vector whose value and gradient have polynomial growth. The mean-value estimate for `F`, Hölder's inequality, SC54 at order four, and uniform higher moments give

\[
\|F(U)-F(\widehat U)\|_{L^2}
\le C_F(\lambda^{1/4}+\lambda\sqrt N).
\tag{SC60}
\]

Moreover, for real `s,t`, `|e^s-e^t|<=|s-t|(e^s+e^t)`. Apply Hölder with exponents `(4,4,2)` to the product of `F(widehat U)`, `S_t-widehat S_t`, and `e^{S_t}+e^{widehat S_t}`. Equations SC57--SC60 control the numerator errors under the natural tilts. They also control the difference of the normalizers; these are bounded below by `1` and `e^{-N epsilon}`, respectively. Consequently,

\[
\boxed{
\left|E_{P_{h(t)}}F(U)-E_{\widehat P_{h(t)}}F(\widehat U)\right|
\le C_{F,g,\mathcal T,H,\omega}
 \left(\lambda^{1/4}+\lambda\sqrt N\right),}
\tag{SC61}
\]

uniformly on the fixed compact parameter set. Continuous polynomial-growth `F` also converge by truncation and uniform moments, without claiming this particular Lipschitz rate. Products of arbitrary fixed powers of the coordinates are included.

There is additionally a direct relative estimate for normalized nonlinear exponential probes. For an output coefficient vector `v`, independent observation noise gives the exact identities

\[
\begin{split}
E_{P_h}e^{\sum_i v_iY_i}
 &=e^{\omega^2\|v\|_2^2/2}\frac{Z_{h+v}}{Z_h},\\
E_{\widehat P_h}e^{\sum_i v_i\widehat Y_i}
 &=e^{\omega^2\|v\|_2^2/2}\frac{\widehat Z_{h+v}}{\widehat Z_h}.
\end{split}
\tag{SC62}
\]

Whenever `h` and `h+v` lie in the constructed source interval, SC42 implies

\[
\left|\log
\frac{E_{\widehat P_h}e^{\sum_i v_i\widehat Y_i}}
     {E_{P_h}e^{\sum_i v_iY_i}}\right|
\le2N\epsilon.
\tag{SC63}
\]

This identity compares observables under the natural source joint laws. It does not identify a tilt of the Gaussian output with the original physical source experiment.

## 10. A simultaneous physical-scale window

Take

\[
K=L^2,\qquad \epsilon=L^{-3}.
\tag{SC64}
\]

Then `B^2=O(log L)` and `lambda=epsilon/[Gamma(1+B^2)]`. The zero-source record bound SC37 becomes SC1; the raw-bad contribution is `O(1)`. Under the fixed normalized-source family in section 9, SC40 has a raw-bad contribution `O(L)`, still dominated by `O(L^{3/2}log^2L)`. The approximate sourced code law satisfies the same bound up to a bounded multiplicative factor in the bad probability when `N epsilon` is bounded, by SC43 and data processing.

For `N=(R/L)^3`,

\[
N\epsilon=R^3/L^6\longrightarrow0
\quad\hbox{if}\quad L\gg R^{1/2}.
\tag{SC65}
\]

Also `lambda sqrt N<=epsilon sqrt N ->0` in this window, so every coupling moment and every normalized natural-source polynomial probe in section 9 converges.

The existing original-field estimate FE4 is

\[
\|U(f)-\Xi_R(f)\|_{L^p}
\le C_{p,f}\left[L/R+\sqrt{\kappa_{R,L,\omega}}\right],
\quad
\kappa_{R,L,\omega}=\omega^2(R/L)^3 V(L)/V(R).
\tag{SC66}
\]

The established actual original-model bounds `c R^{13/3}<=V(R)` and `V(L)<=C L^5` imply

\[
\kappa_{R,L,\omega}\le C\omega^2 L^2/R^{4/3}.
\tag{SC67}
\]

Thus fixed `omega>0` allows SC2. Combining SC54 and SC66, on the explicit original/encoded coupling,

\[
\|\widehat U(f)-\Xi_R(f)\|_{L^p}
\le C_{p,f,H,\omega}
\left[\lambda^{1/p}+\lambda\sqrt N+L/R+\sqrt\kappa\right]
\tag{SC68}
\]

for every fixed even `p`. This proves equality of all fixed compactly supported test-pairing mixed-moment limits between the decoded and original fields along this window, whenever the limits exist. No existence or uniqueness of a scaling limit is being supplied.

For smooth physical source profiles, replacing the step source `S_t` by the original normalized lattice source `sum_r t_r Xi_R(g_r)` has `L^p` error `O(L/R)` by FE14. Its original DSS exponential budget is uniform. The same Hölder argument used in section 9 therefore transfers SC61 to the actual original normalized physical source family, with additional error
`O(L/R+sqrt(kappa))` for the output probes. In particular, the following error tends to zero uniformly on a compact source-parameter set:

\[
C\left[\lambda^{1/4}+\lambda\sqrt N+L/R+\sqrt\kappa\right].
\tag{SC69}
\]

There is a useful general tradeoff behind the simple choice SC64. For `3/2<alpha<4`, take `epsilon=L^{-alpha}` and balance the exceptional-record threshold as `K=max(2,L^{4-alpha})`. For sufficiently large `L`, `K/epsilon=L^4`, so the logarithmic budget stays of order `log L`. The good-record cost is `O(L^{alpha/2}log^2L)`. The zero-source bad-record cost is `O(L^{alpha-2})`, which is at most `O(L^{alpha/2})` because `alpha<4`. Under the bounded normalized physical source family, its bad-record cost is `O(L^2/sqrt K)=O(L^{alpha/2})`. Thus the actual zero-source and actual bounded-source expected record entropies have the same bound `O(L^{alpha/2}log^2L)`. The approximate sourced law has that bound as well when `N epsilon` is bounded, by SC43. The simultaneous sufficient window remains

\[
R^{3/(3+\alpha)}\ll L\ll R^{2/3}.
\tag{SC70}
\]

Every such entropy bound is subarea. The lower exponent approaches `3/7` as `alpha` approaches four from below; this is a sufficient tradeoff of this construction, not a sharpness statement or a lower bound on other encodings.

In particular, `alpha=2` gives `K=L^2`, `epsilon=L^{-2}`, and

\[
H(C_i)=O(L\log^2L),\qquad
N\epsilon=R^3/L^5\longrightarrow0,
\qquad R^{3/5}\ll L\ll R^{2/3},
\tag{SC71}
\]

for the zero-source law and both natural sourced record laws just specified. This gives a smaller record cost than SC64. The original `alpha=3` choice in SC64 retains the wider lower-scale window `R^{1/2}<<L` at cost `O(L^{3/2}log^2L)` per block; the two choices exhibit different accuracy and record-cost tradeoffs.

No independence of records is needed for the joint entropy bound. Entropy subadditivity gives, under each of these laws,

\[
H(C_I)\le\sum_{i\in I}H(C_i)
 =O\!\left(R^3L^{\alpha/2-3}\log^2L\right).
\tag{SC72}
\]

Consequently, for every fixed `eta>0`, parameters can be chosen within the sufficient window so that this total expected record information is `O(R^{3/2+eta})`. Explicitly, take `alpha=3/2+u` with small fixed `u>0`, and `L=R^{2/3-delta}` along compatible integer scales, where `delta>0` is small enough that `2/3-delta>3/(9/2+u)`. The power in SC72 is

\[
\frac32+\frac u3+\delta\left(\frac94-\frac u2\right).
\tag{SC73}
\]

First choose `u` and then `delta` small enough to keep this exponent strictly below `3/2+eta`; the strict margin absorbs `log^2L`. This is a sufficient upper bound, with no optimality claim. It counts the stored boundary records, not the decoder's fresh randomness for latent sampling and Gaussian observation. It also supplies no locality estimate for the full correlated prior `mu_C` in SC47.

The statement here concerns finitely many fixed compactly supported nonlinear probes and their moments and natural source responses. It does not, solely from this finite-window construction, assert a new whole-space `S'` tightness theorem.

### 10.1. A source error which propagates through the exact Gaussian RG

The complete normalized-source comparison also meets the stronger metric identified in [gaussian-source-transport.md](gaussian-source-transport.md), rather than only a relative entropy density. Write `P^Y` and `widehat P^Y` for the zero-source output marginals in the same finite window. Put `delta=N epsilon<=1`, and let `h` lie in a physical source family with `Z_h<=M`. Its Gaussian-corrected source Hellinger distance is

\[
\mathcal H_{\omega,h}(P^Y,\widehat P^Y)^2
=e^{-\omega^2|h|^2/2}\int e^{h\cdot y}
       (\sqrt{p^Y(y)}-\sqrt{\widehat p^Y(y)})^2\,dy.
\tag{SC74}
\]

Both output laws here have a positive latent representation with the same independent Gaussian noise. Their corrected source masses are exactly `Z_h` and `widehat Z_h`. Their normalized source-weighted output laws, after the same deterministic translation by `-omega^2 h`, are the natural source observations already compared in SC44. Let `H_norm` denote their ordinary normalized Hellinger distance. Projection of SC44 and `H_norm^2<=D` give `H_norm^2<=3 delta`. The unnormalized Hellinger identity and SC42 therefore imply

\[
\begin{split}
\mathcal H_{\omega,h}^2
&=(\sqrt{Z_h}-\sqrt{\widehat Z_h})^2
       +\sqrt{Z_h\widehat Z_h}\,H_{\rm norm}^2\\
&\le M(e^{\delta/2}-1)^2+3Me^{\delta/2}\delta
\le6M\delta.
\end{split}
\tag{SC75}
\]

The source budget `M` is uniform on the normalized physical families of section 9. This estimate controls complete finite-window densities and includes the reweighted code prior; no division by the number of sites appears.

Let `R^(k)` be any finite composition of the exact GF Gaussian block maps, with total linear map `A_k` and the same observation noise. The source identity and Hellinger contraction GT11--GT16 give

\[
\boxed{
\mathcal H_{\omega,t}
  (\mathcal R^{(k)}P^Y,\mathcal R^{(k)}\widehat P^Y)
\le\mathcal H_{\omega,A_k^{\mathsf T}t}(P^Y,\widehat P^Y)
\le\sqrt{6M N\epsilon}.}
\tag{SC76}
\]

The pulled-back source must belong to the constructed source interval and retain the stated physical Laplace budget; the fine window must contain the full preimage of the requested coarse outputs. With these conditions paid, `k` may vary with the physical scale, since the estimate adds no step-dependent constant. The approximate law remains a positive Gaussian convolution under this map. GT17--GT23 then transfer the naturally sourced output laws and every fixed magnetic response order when the corresponding enlarged finite-source box is included. This provides source-faithful finite-depth iteration of the compressed **law**. It does not localize the correlated code prior or give a contraction of its complete interaction norm.

## 11. What has and has not been reduced

The actual boundary record needed to predict the complete smoothed collective source kernel has been reduced from an area-size raw string to subarea expected information. Its decoder reconstructs the whole scalar output distribution and a continuum of normalized natural magnetic-source laws, with source-independent code parameters. Gaussian smoothing turns the quantified mean and mass-transport costs into both directions of conditional relative entropy. The exact full interacting code prior is then retained while the errors compose with the original normalization.

This differs from storing a conditional mean, matching a finite Taylor polynomial of the source, or bounding only a generated Laplace transform. Those objects alone do not prove SC34 or SC44. It also differs from microscopic-kernel reconstruction: all original spin configurations behind a collective value are deliberately discarded, and the area-information obstruction still applies to reconstructing them.

The remaining strong-reference issue is precise. The action `-log mu_C` in SC47 is the pushforward of the original boundary action through a local deterministic code, but no controlled interaction norm for it has been derived. Its information cost is lower under the actual law, yet this is not a summability or contraction estimate. The rare exact branch also prevents a subarea worst-case alphabet claim. A next constructive step would have to localize or renormalize this actual correlated code prior while preserving SC42 and the macroscopic coupling budget, rather than replacing that prior by independent records.

The construction directly controls magnetic source profiles. A whole anisotropic temperature sheet would additionally have to retain the original directional bond sources, including cross-block bonds, or establish a corresponding joint exponential-square budget and conditional source approximation for those statistics. The existing PS theorem retains them exactly with the raw boundary. No temperature derivative or thermal eigenvalue follows from the present scalar reduction.

## 12. Inputs and relation to the neighboring units

* [gaussian-field-equivalence.md](gaussian-field-equivalence.md), especially FE8--FE14 and FE4--FE5: original signed-source Laplace control and comparison with the actual spin distribution field. These are used as established original-model inputs.
* [gaussian-block-renormalization.md](gaussian-block-renormalization.md): actual variance normalization, exact Gaussian output coordinates, and the original variance growth bounds used in SC67.
* [gaussian-source-transport.md](gaussian-source-transport.md), GT11--GT23: exact physical source pullback, Gaussian-corrected Hellinger contraction and finite-response consequences. SC74--SC76 combine these identities with the complete conditional-kernel construction and its total error budget.
* [boundary-information-barrier.md](boundary-information-barrier.md): microscopic boundary-kernel information is an area obstruction. The present reduced target is the complete Gaussian collective source kernel, so the obstruction's target has not been silently weakened inside its statement.
* [surface-fiber-renormalization.md](surface-fiber-renormalization.md) and [physical-parameter-fibers.md](physical-parameter-fibers.md): exact complete action and physical source fibers with an explicit raw strong reference. The present construction reduces average boundary information for magnetic collective predictions but does not yet give a replacement weak-tail RG law for its code prior.
* Session-2 [balaban-soft-channel.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-soft-channel.md): distinguishes actual natural Gaussian observations from generated source tilts and pays the precision/source cost for microscopic soft observations. The present finite-mixture conditional-law decoder is a different construction and does not repeat that spinwise precision budget.
* Session-8 [anchor-noise-threshold.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/anchor-noise-threshold.md): its sampled-source variance budget is not used as an approximation to a full conditional law here.
* Ding, Song and Sun, [A New Correlation Inequality for Ising models with external fields](https://arxiv.org/html/2107.09243v3), Corollary 1.3. The primary statement was opened and read at the scope used in SC9 and SC57. It bounds truncated spin correlations on the original ferromagnetic graph at arbitrary real fields by their zero-field values. All uses here are on that original graph; no posterior ferromagnetism is assumed.

SC10--SC65 and SC68--SC76 are derivations in this note. The Gaussian convolution estimate SC33 and the elementary bounded-variable exponential estimate in SC25 are proved above, so their exact conventions and constants are explicit.
