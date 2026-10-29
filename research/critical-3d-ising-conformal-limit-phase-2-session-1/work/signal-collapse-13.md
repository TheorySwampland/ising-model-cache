# The marginal obstruction and an unconditional signal dichotomy

Fourteenth exploration batch for phase-2-session-1, continuing [overlap-signal-13.md](overlap-signal-13.md). Baseline `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. Date: 2026-10-28 (America/Los_Angeles). Author derivation without an independent review. The statements below use the original critical cubic two-point function, MMS, the original infrared bound, the specified Duminil-Copin--Panis inequalities, and the positive-cone optimization proved in the companion manuscript.

## 1. Main statement

Retain

\[
j(n)=G(ne_1),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
B_R=\sum_{x\in\Lambda_R}G(x)^2,\qquad
Q_R=\frac{\chi_R^2}{R^3B_R}.
\tag{SC1}
\]

For a fixed compact positive source and a physical observation box containing its positivity box, the preceding SG29 identifies `A_R^*` with `Q_R` up to fixed positive constants. Section 9 also controls every finite observation set anywhere in the lattice, without a diameter or cardinality restriction. The conclusions are:

* `Q_R -> 0` is equivalent to slow variation of `B_R`: for each fixed `lambda>0`, `B_{lambda R}/B_R -> 1`.
* Equivalently, the probability measure proportional to `G(x)^2 1_{Lambda_R}(x)` concentrates on distances `o(R)` after rescaling by `R`.
* In that collapse branch, Duminil-Copin--Panis forces the critical two-point exponent to exist and equal the endpoint `eta=1/2`: uniformly in direction, `G(x)=|x|^{-3/2+o(1)}`. It also gives `chi_R=R^{3/2+o(1)}` and `Q_R=R^{-o(1)}` in logarithmic-exponent notation.
* Therefore there is an unconditional dichotomy: either a fixed positive optimized signal survives along an unbounded scale sequence, or the bubble is slowly varying and the two-point function has exactly this marginal exponent. No exponent-existence hypothesis is made.
* Quantitatively, `Q_R>=c/R` for all large `R`, and along an unbounded sequence `Q_R>=c/log R`. More generally, the sum of the signals on dyadic scales controls `log B_R` from below and diverges at least like `log log R`.

These are results about the availability and obstruction of the original overlap signal. The dyadic sum is not an additive physical-deficit budget and does not imply that observations on different scales are orthogonal.

## 2. Quantitative bubble-annulus criterion

For fixed `lambda>1`, define the fraction of the bubble in its outer annulus by

\[
\theta_{R,\lambda}=1-\frac{B_{R/\lambda}}{B_R}.
\tag{SC2}
\]

For all sufficiently large `R` (depending on `lambda`), there are dimension constants such that

\[
\boxed{
c\lambda^{-6}\theta_{R,\lambda}
\le Q_R
\le C\bigl(\lambda^{-3}+\theta_{R,\lambda}\bigr).
}
\tag{SC3}
\]

Only fixed factors are important, and integer rounding is absorbed once `R>=C lambda`.

**Lower bound.** Let `m=floor(R/lambda)`. For points in the annulus, MMS and axis monotonicity give `G(x)<=j(m)`. On the other hand,

\[
\chi_R\ge\sum_{x\in\Lambda_{\lfloor m/3\rfloor}}G(x)
\ge c m^3j(m)\ge c\lambda^{-3}R^3j(m).
\tag{SC4}
\]

The number of annulus sites is at most `C R^3`. Hence
`B_R-B_{R/lambda}<=C R^3 j(m)^2<=C lambda^6 chi_R^2/R^3`. Divide by `B_R`.

**Upper bound.** Split the susceptibility into its inner box and outer annulus, and apply Cauchy--Schwarz separately:

\[
\chi_R
\le |\Lambda_{R/\lambda}|^{1/2}B_{R/\lambda}^{1/2}
+|\Lambda_R|^{1/2}(B_R-B_{R/\lambda})^{1/2}.
\tag{SC5}
\]

Squaring and dividing by `R^3 B_R` gives the claimed upper bound. This half does not require MMS.

Consequently, a positive all-scale `Q_R` floor is equivalent to the existence of fixed `lambda>1` and `delta>0` such that `theta_{R,lambda}>=delta` at every sufficiently large scale. More precisely, if `Q_R>=a>0`, choose `lambda` so large that `C lambda^{-3}<=a/2`; then `theta_{R,lambda}>=a/(2C)`. Conversely a fixed annular fraction gives the positive lower bound in SC3. The same equivalence holds with an explicitly unbounded scale set in place of all scales.

This restates the signal task as macroscopic non-concentration of the squared two-point function. It is stronger than mere divergence of the bubble.

## 3. Exact characterization of signal collapse

Suppose first that `Q_R -> 0`. The lower bound in SC3, for any fixed `lambda`, implies `theta_{R,lambda}->0`. Therefore

\[
\frac{B_{R/\lambda}}{B_R}\longrightarrow1.
\tag{SC6}
\]

Replacing `R` by `lambda R` proves the usual slow-variation statement for factors greater than one; factors below one follow by inversion. Conversely, if `B_R` is slowly varying, take the limsup in the upper bound of SC3 at each fixed `lambda`. This gives `limsup Q_R<=C lambda^{-3}`. Send `lambda` to infinity to obtain `Q_R->0`.

An equivalent measure statement uses

\[
\nu_R=\frac1{B_R}\sum_{x\in\Lambda_R}G(x)^2\delta_{x/R}.
\tag{SC7}
\]

It is a probability measure on a fixed compact cube. Equations SC2 and SC6 show

\[
Q_R\to0\quad\Longleftrightarrow\quad
B_R\text{ is slowly varying}\quad\Longleftrightarrow\quad
\nu_R\Rightarrow\delta_0.
\tag{SC8}
\]

The last statement concerns this explicitly defined bubble measure, not a spin-field scaling limit.

## 4. Spectral meaning

Let `G_R` be the original spin covariance restricted to `Lambda_R`. Row sums and the constant-vector Rayleigh quotient, together with MMS fixed-dilation comparison, give

\[
\|G_R\|_{\mathrm{op}}\asymp\chi_R,
\qquad
\operatorname{tr}(G_R^2)\asymp R^3B_R.
\tag{SC9}
\]

For the first lower bound, sum over `x` in `Lambda_{R/2}` and differences `y-x` in `Lambda_{R/2}`, divide the resulting quadratic form by `|Lambda_R|`, and use `chi_{R/2}≈chi_R`. The second lower bound is identical with `G^2` in place of `G`; the upper bounds follow from full containing row sums.

Thus

\[
\boxed{
Q_R\asymp
\frac{\lambda_1(G_R)^2}{\sum_j\lambda_j(G_R)^2}.
}
\tag{SC10}
\]

Positive optimized overlap signal requires the leading spin-covariance mode to carry a fixed fraction of the squared spectrum. Growth of that eigenvalue alone, such as the previous necessary `lambda_1>=cR`, is insufficient. If `Q_R->0`, every fixed number of leading modes carries a vanishing fraction:

\[
\frac{\sum_{j=1}^m\lambda_j(G_R)^2}{\sum_j\lambda_j(G_R)^2}
\le C mQ_R\longrightarrow0
\quad(m\text{ fixed}).
\tag{SC11}
\]

Equivalently the spectral participation ratio `tr(G_R^2)/||G_R||op^2` diverges. This is an exact original-covariance criterion rather than a statement about a surrogate Gaussian model.

## 5. Duminil-Copin--Panis forces the marginal exponent in the collapse branch

The primary source is [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). At the prescribed critical point, its equation (1.41), obtained from Theorem 1.3, gives

\[
j(n)\ge\frac{c}{n^{3/2}\sqrt{B_{4n}}}
\qquad(n\ge n_0).
\tag{SC12}
\]

The beta factor is absorbed into the fixed model constant. MMS and Cauchy--Schwarz give the matching exponent-level upper bound

\[
j(n)\le C\frac{\chi_n}{n^3}
\le C n^{-3/2}\sqrt{B_n}.
\tag{SC13}
\]

If `Q_R->0`, then `B_R` is slowly varying and nondecreasing. In particular for every `epsilon>0`, eventually `B_{2R}/B_R<=2^epsilon`; iteration yields `B_R<=C_epsilon R^epsilon`. Since `B_R>=1`,

\[
\frac{\log B_R}{\log R}\longrightarrow0.
\tag{SC14}
\]

Equations SC12--SC14 imply

\[
j(n)=n^{-3/2+o(1)}.
\tag{SC15}
\]

MMS transfers this uniformly to all directions through `j(3|x|)<=G(x)<=j(|x|)`. Thus the critical exponent exists and is exactly `eta=1/2`. This conclusion is obtained from signal collapse; no a priori existence of the exponent was assumed.

Also `chi_R>=cR^3j(floor R)` and `chi_R<=C R^{3/2}sqrt(B_R)` imply

\[
\chi_R=R^{3/2+o(1)}.
\tag{SC16}
\]

Keeping SC12 quantitatively gives

\[
Q_R\ge\frac{c}{B_R B_{cR}}\ge\frac{c'}{B_R^2},
\tag{SC17}
\]

where fixed-dilation comparison handles the harmless constant `c` in the argument. In the collapse branch this shows `log Q_R/log R -> 0`: the signal can vanish, but not with a fixed positive power of `R`. This logarithmic-exponent statement does not assert that `Q_R` itself is slowly varying.

The alternatives are therefore precise. Either `limsup_R Q_R>0`, giving a positive optimized signal on an unbounded scale sequence, or `Q_R->0`, in which case SC8 and SC15--SC17 all hold. If the two-point exponent does not exist, the first alternative must hold. If the exponent exists below the endpoint, the first alternative also holds; this recovers the preceding record-scale result without making exponent existence part of the dichotomy's premise.

## 6. An unconditional finite-scale lower bound

One can extract a further lower bound from the full Duminil-Copin--Panis inequality without entering the collapse branch. Define

\[
H_R=\sum_{k=0}^{\lfloor R\rfloor}(k+1)j(k).
\tag{SC18}
\]

The infrared bound `j(k)<=C/(k+1)` and MMS shell comparison imply

\[
B_R\le C H_R\le C\sqrt{\chi_R}.
\tag{SC19}
\]

For the second inequality, split the sum defining `H_R` at an integer `M`. Its initial part is at most `C M`, while its tail is at most
`M^{-1}sum_{k<=R}(k+1)^2j(k)<=C chi_R/M`. Taking `M` comparable to `sqrt(chi_R)` proves the bound, with fixed constants absorbing the case `M>R` or small `R`.

Theorem 1.3 in the primary paper reads at criticality

\[
j(n)\left[\chi_{4n}+n\sum_{0\le k\le4n}(k+2)j(k)\right]\ge c.
\tag{SC20}
\]

The first term is at most `C n H_{4n}` by shell comparison. Axis monotonicity gives `H_{4n}<=C H_n` by grouping the weighted sum into blocks of length four. Consequently

\[
j(n)nH_n\ge c.
\tag{SC21}
\]

The MMS estimate `j(n)<=C chi_n/n^3` and SC19 now yield

\[
\chi_n H_n\ge c n^2,
\qquad \chi_n^{3/2}\ge c n^2,
\qquad\boxed{\chi_n\ge c n^{4/3}.}
\tag{SC22}
\]

Returning to SC19,

\[
\boxed{Q_R\ge c\frac{\chi_R^{3/2}}{R^3}\ge\frac{c'}R}
\quad(R\ge R_0).
\tag{SC23}
\]

Monotonicity and fixed-dilation comparison extend the integer-scale argument to all sufficiently large real `R`. The stronger model-dependent bound SC17 and SC23 may be used together; neither gives a positive constant floor.

## 7. A quantitative signal budget on dyadic scales

Shell counting and MMS give, for all large real `R`,

\[
B_{2R}-B_R\le C R^3j(\lfloor R\rfloor)^2
\le C\frac{\chi_R^2}{R^3}
=C Q_R B_R.
\tag{SC24}
\]

Thus, for a fixed dimension constant `C_0`,

\[
\log B_{2R}-\log B_R\le C_0 Q_R.
\tag{SC25}
\]

Summing over `R=2^k` gives the exact useful implication

\[
\sum_{k=k_0}^{n-1}Q_{2^k}
\ge\frac1{C_0}\log\frac{B_{2^n}}{B_{2^{k_0}}}.
\tag{SC26}
\]

Duminil-Copin--Panis Remark 1.9 gives `B_{16m}^2>=c log m` in dimension three. Insert `m=2^{n-4}` into SC26 to obtain

\[
\boxed{
\sum_{k=k_0}^{n-1}Q_{2^k}\ge\frac1{2C_0}\log n-C_{k_0}.
}
\tag{SC27}
\]

In particular, there are arbitrarily large `k` with

\[
Q_{2^k}\ge\frac1{4C_0 k},
\qquad
\limsup_{R\to\infty}(\log R)Q_R\ge c>0.
\tag{SC28}
\]

Otherwise the tail of the sum would have logarithmic coefficient less than the one forced by SC27. SG29 transfers these statements to the optimized signal, changing only fixed source-dependent constants.

Conversely, if `Q_R<=epsilon` after some scale, SC25 gives an upper growth exponent at most `C epsilon` for `B_R`. If `limsup log B_R/log R=b>0`, SC26 forces a positive `limsup Q_R` quantitatively in terms of `b`. These statements retain their actual all-scale or subsequence quantifiers.

The sum in SC27 is a scalar statement about two-point geometry at different scales. It is not the variance of one combined experiment, and it cannot be added into a physical fourth-cumulant lower bound without a new same-law response argument.

## 8. Why the adopted two-point input cannot exclude the marginal branch

There is an analytic obstruction at the level of the adopted two-point hypotheses. It is not a counterexample to the original Ising problem. Consider the explicit comparison kernel

\[
G_*(x)=(1+|x|_1)^{-3/2}.
\tag{SC29}
\]

It has `G_*(0)=1`, is nonnegative, satisfies the MMS comparison with `j_*(n)=(1+n)^{-3/2}`, satisfies both the original pointwise infrared upper bound and the older Simon lower power bound, and has

\[
\chi_R^*\asymp R^{3/2},\qquad
B_R^*\asymp\log R,\qquad
Q_R^*\asymp1/\log R.
\tag{SC30}
\]

It is positive definite and has coordinate reflection-positive covariance. Indeed

\[
G_*(x)=\frac1{\Gamma(3/2)}\int_0^\infty
s^{1/2}e^{-s}\prod_{a=1}^3e^{-s|x_a|}\,ds.
\tag{SC31}
\]

Each one-dimensional exponential kernel is positive definite; across a coordinate reflection its reflected kernel factors into a positive rank-one normal factor and positive-definite transverse factors. Positive mixtures preserve these covariance properties.

The Duminil-Copin--Panis Theorem 1.3 lower inequality is also satisfied with a fixed positive constant: `H_R^*≈R^{1/2}`, so `j_*(R)[chi_{4R}^*+R H_{4R}^*]≈1`. Its bubble divergence and quantitative lower-growth consequences hold as well.

Even the two-point reflected lower expression in Theorem 1.2 is compatible with this kernel. In its sum, restrict `x_1,x_2,x_3` to `[n/8,n/4]` and choose `y=x+e_1`. There are order `n^3` such edges. The difference `G_*(x)-G_*(R_n x)` is bounded below by `c n^{-3/2}`, because the first `l1` distance is at most `3n/4` and the reflected distance at least `2n`. The other factor `G_*(y-R_n y)` is also at least `c n^{-3/2}`. Their restricted sum is therefore bounded below by a fixed positive constant.

This comparison kernel is not being declared the covariance of a nearest-neighbor critical Ising pair law. Its purpose is narrower and rigorous: the adopted covariance, reflection, MMS, infrared, and Duminil-Copin--Panis two-point inequalities alone permit a vanishing `Q_R`. Additional original-model information is required to select the positive-signal alternative. The annulus criterion SC3 or the spectral criterion SC10 specifies exactly what that information must prevent.

## 9. Arbitrarily distant observations cannot evade signal collapse

### Statement

Work in the prescribed critical cubic free state. Fix a nonzero nonnegative `f` in `C_c^infty(R^3)` and the original source

\[
X_R=b_R\sum_xf(x/R)\sigma_x,\qquad b_R>0,
\quad C_R=E X_R^2,\quad g_{R,i}=E X_R\sigma_i,
\quad h_{R,i}=g_{R,i}^2/C_R.
\tag{SX1}
\]

No restriction is placed on the positive amplitude `b_R`. It can be the original fixed-power amplitude; all following ratios cancel it.

For every finite observation set `I`, let `A_I(R)` be the optimal signal from SG2--SG3, with the original allocation condition `D_u(G_I o G_I)D_u<=I`. Define

\[
\mathcal A_\infty(R)=\sup_{I\subset\mathbb Z^3,\ I\text{ finite}}\mathcal A_I(R),
\qquad Q_R=\frac{\chi_R^2}{R^3B_R},
\qquad\varepsilon_R=\sup_{s\ge R}Q_s.
\tag{SX2}
\]

The supremum defining `epsilon_R` is over all real scales. Cauchy--Schwarz gives `Q_s<=|Lambda_s|/s^3`, so it is finite for `R>=1`. The observation sets in `A_infty` may have arbitrarily many points, arbitrarily large diameter, and arbitrary distances from the compact source.

#### Theorem SX-A

There exist `R_f,c_f,C_f>0`, independent of `R`, `b_R`, and the observation set, such that for every real `R>=R_f`,

\[
\boxed{
c_f Q_R\le\mathcal A_\infty(R)
\le\min\{1,C_f\varepsilon_R\}.
}
\tag{SX3}
\]

In particular

\[
\boxed{
\mathcal A_\infty(R)\to0
\quad\Longleftrightarrow\quad Q_R\to0.
}
\tag{SX4}
\]

This removes the two-sided power-law hypothesis from the no-far-escape conclusion. The sharp power-law rates in SG32 remain separate stronger quantitative statements; SX3 alone does not replace its tail supremum by the single-scale `Q_R`.

### Source bound on distant shells

Choose a real center `z_0` and `L>0` such that `supp f` is contained in `z_0+[-L,L]^3`. The center at lattice scale is `c_R=Rz_0`, which need not be a lattice site. SG26--SG27 give

\[
C_R\ge c_f b_R^2R^3\chi_R,
\qquad\sup_i h_{R,i}\le C_f\chi_R/R^3.
\tag{SX5}
\]

Let

\[
L_f\ge\max\{1,2L\},\qquad s_k=L_f2^kR,
\]
\[
S_0=\{i:|i-c_R|_\infty\le s_0\},\qquad
S_k=\{i:s_{k-1}<|i-c_R|_\infty\le s_k\}\quad(k\ge1).
\tag{SX6}
\]

For `i` in `S_k`, `k>=1`, and a source site `x`,

\[
|i-x|_\infty\ge s_{k-1}-LR\ge s_k/4.
\tag{SX7}
\]

Let `j(n)=G(ne_1)`. MMS and the source's order-`R^3` number of sites give

\[
g_{R,i}\le C_f b_RR^3j(\lfloor s_k/4\rfloor),
\qquad
h_{R,i}\le C_f\frac{R^3j(\lfloor s_k/4\rfloor)^2}{\chi_R}.
\tag{SX8}
\]

MMS also gives, for all sufficiently large real `s`,

\[
j(\lfloor s/4\rfloor)\le C\frac{\chi_s}{s^3},
\qquad
j(\lfloor s/4\rfloor)^2\le C\frac{Q_sB_s}{s^3}.
\tag{SX9}
\]

For the first inequality, sum the MMS lower bound over the box of radius `floor(floor(s/4)/3)`, which has order `s^3` sites and lies inside `Lambda_s`. The second equality is then the definition of `Q_s`. Integer rounding is harmless uniformly after increasing `R_f` once.

Thus shell suprema `H_k=sup_{i in S_k}h_{R,i}` obey

\[
H_0\le C_f\chi_R/R^3,
\quad
H_k\le C_f\min\left\{
\frac{\chi_R}{R^3},
\frac{R^3Q_{s_k}B_{s_k}}{\chi_R s_k^3}
\right\}\quad(k\ge1).
\tag{SX10}
\]

### Reduction of every finite observation to a scalar shell series

Fix any finite `I` and any nonnegative trial vector `v` supported on `I`. Let `m_k=sum_{i in I cap S_k}v_i`. Only finitely many `m_k` are nonzero. Since `K_{ij}=G(i-j)^2` is nonnegative, all cross-shell terms can be discarded from its quadratic form. The deterministic SG20 energy bound, applied within the box of radius `s_k` centered at `c_R`, gives

\[
v^TKv\ge\sum_k\sum_{i,j\in I\cap S_k}v_iK_{ij}v_j
\ge c\sum_k\frac{B_{s_k}}{s_k^3}m_k^2.
\tag{SX11}
\]

The constant is independent of `k,R,I`, and the real center: the partition proof of SG20 applies to any containing box, without requiring its center to be integral. On the other hand `h_R^Tv<=sum H_k m_k`. Cauchy--Schwarz therefore yields

\[
\frac{(h_R^Tv)^2}{v^TKv}
\le C\sum_k H_k^2\frac{s_k^3}{B_{s_k}}.
\tag{SX12}
\]

For the central shell, SX10 and monotonicity of `B` give

\[
H_0^2\frac{s_0^3}{B_{s_0}}
\le C_f\frac{\chi_R^2s_0^3}{R^6B_{s_0}}
=C_fQ_R L_f^3\frac{B_R}{B_{s_0}}
\le C_f Q_R.
\tag{SX13}
\]

For the other shells define

\[
z_k=\frac{\chi_R^2s_k^3}{R^6B_{s_k}}
=Q_R\left(\frac{s_k}{R}\right)^3\frac{B_R}{B_{s_k}}>0.
\tag{SX14}
\]

Because `s_k>=R`, SX10 implies

\[
H_k^2\frac{s_k^3}{B_{s_k}}
\le C_f\min\left\{z_k,\frac{Q_{s_k}^2}{z_k}\right\}
\le C_f\min\left\{z_k,\frac{\varepsilon_R^2}{z_k}\right\}.
\tag{SX15}
\]

This is a source-weighted estimate of the actual cone projection. It has not replaced the original source by a field normalization or changed the overlap covariance.

### Geometric summation in the small-tail-signal regime

The exact preceding estimate SC24 is

\[
1\le\frac{B_{2s}}{B_s}\le1+C_0Q_s
\quad(s\ge s_0^{\mathrm{fixed}}).
\tag{SX16}
\]

Choose a fixed `epsilon_0>0` so that `C_0 epsilon_0<=1`. If `epsilon_R<=epsilon_0`, every scale in SX14 satisfies

\[
1\le\frac{B_{s_{k+1}}}{B_{s_k}}\le2,
\qquad
4\le\frac{z_{k+1}}{z_k}
=8\frac{B_{s_k}}{B_{s_{k+1}}}\le8.
\tag{SX17}
\]

For any positive sequence growing by at least a factor four, and any `epsilon>0`,

\[
\sum_{k\ge1}\min\{z_k,\varepsilon^2/z_k\}
\le\frac83\varepsilon.
\tag{SX18}
\]

Indeed, before the last index with `z_k<=epsilon`, sum the geometrically increasing sequence backwards to get at most `4epsilon/3`. After it, the reciprocal terms decrease by at least a factor four and give at most `4epsilon/3`. If the initial term already exceeds `epsilon`, only the second part occurs. Such a crossing always occurs because `z_k` tends to infinity under the growth bound. This estimate is independent of the initial `z_1` and of the number of occupied shells.

Combine SX12--SX18 and `Q_R<=epsilon_R`:

\[
\frac{(h_R^Tv)^2}{v^TKv}\le C_f\varepsilon_R.
\tag{SX19}
\]

The positive-cone optimization SG3 now gives the same bound for every finite `I`, and hence for `A_infty(R)`.

### Completion and quantifier

If `epsilon_R>epsilon_0`, the original-law projection bound SG12 supplies

\[
\mathcal A_\infty(R)\le1\le\varepsilon_R/\varepsilon_0.
\tag{SX20}
\]

Together with the small-tail regime this proves the upper half of SX3. The lower half follows by choosing the finite physical observation box from SG29, for which `A_I(R)>=c_f Q_R`. All constants depend only on the fixed source profile and fixed original model, and every estimate holds for all sufficiently large real `R`.

If `Q_R->0`, then its positive tail supremum `epsilon_R` also tends to zero, so SX3 forces `A_infty(R)->0`. Conversely, the lower bound in SX3 forces `Q_R->0` whenever `A_infty(R)->0`. This proves SX4 without a power-law assumption and without restricting how the finite observation set may grow with `R`.

Combining SX4 with SC8 and SC15 yields the enlarged collapse statement

\[
\boxed{
\mathcal A_\infty(R)\to0
\iff Q_R\to0
\iff B_R\text{ is slowly varying}
\iff\nu_R\Rightarrow\delta_0.
}
\tag{SX21}
\]

In this branch, the original two-point exponent exists exactly at `eta=1/2`. Conversely, an unbounded sequence of positive signals obtainable by arbitrarily remote finite point-overlap observations exists if and only if an unbounded sequence of positive signals exists already within a fixed physical-size observation box. The two sequences need not be the same; SX3 controls the large-box improvement by a tail supremum and does not claim pointwise equivalence at every scale.

This theorem concerns the original raw overlap signal and its admissible coordinate allocation. It does not establish an actual-posterior even-response estimate, combine signals from different scales, or rule out observation mechanisms outside this class.

## 10. Next useful target

A concrete signal-side target is now: prove that for some fixed `lambda>1,delta>0`, the critical bubble satisfies

\[
B_R-B_{R/\lambda}\ge\delta B_R
\tag{SC32}
\]

on every sufficiently large real scale, or first on an explicitly unbounded scale set. This is equivalent, with preserved quantifiers, to a positive optimized signal for the compact-source physical observation family. If it fails in the strong sense that every fixed-ratio annulus loses its relative mass, the model is forced into the precise marginal branch above. That branch still requires a separate mechanism; it is not a strict negation of the original problem and is not ruled out by the current public two-point theorem.

