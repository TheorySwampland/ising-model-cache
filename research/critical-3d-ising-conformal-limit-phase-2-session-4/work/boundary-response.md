# Positive boundary response and projected Fisher length

Date: 2026-10-28 (America/Los_Angeles). Research baseline: `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. This is a forward exploration in direction 4. The complete unit `ENTRY.md` and the source interface SB1--SB24 were read. The uniform boundary mean bound is still open. No independent verification or novelty claim is made.

## 1. Result and scope

The projected Fisher criterion in the source note is a sufficient condition for the normalized plus-boundary block mean to stay bounded. With a fixed change of the diagnostic Gaussian noise variance from `V_R` to `4 V_R`, the converse also holds, with universal constants. In particular, the Fisher path introduces no additional uniformity requirement at this noise level.

There are two exact paths to the ordinary plus-box endpoint: a finite positive boundary-field path inside the box, and the hard exterior-layer source path of SB20. Write their projected Fisher lengths as `L_R^fin` and `L_R^ext`, using Gaussian noise variance `4 V_R`. The main estimate is

\[
\boxed{
\frac{u_R}{\sqrt5}\le L_R^{\rm fin}\le10(1+u_R),
\qquad
\frac{u_R}{\sqrt5}\le L_R^{\rm ext}\le10(1+u_R).
}
\tag{BR1}
\]

Thus boundedness of either modified length is equivalent to boundedness of `u_R`, and hence to the FK lower-quantile condition SB15. The proof uses stochastic order, the arbitrary-field covariance inequality of Ding--Song--Sun, and a positive cumulative-distribution flux. It does not assume that a Gaussian posterior is ferromagnetic or log-concave.

A second exact result is a quadratic budget for sequential plus pins on the genuine outer layer. If `delta_j` is the increment of the interior block mean caused by the `j`th pin, then, for every ordering,

\[
\boxed{\sum_j\delta_j^2\le V_R.}
\tag{BR2}
\]

The complete variance-loss identity, including its nonnegative third-cumulant remainder, appears in Section 7. This budget bounds the number of individually large increments; it does not control their total sum.

Neither result proves `sup_R u_R<infinity`, supplies pressure-record matched good radii, or establishes a nonzero pressure tangent. The useful reduction is that the remaining obstruction is the total boundary-induced displacement itself, rather than a separate Gaussian path-length cost.

## 2. Actual finite path to the plus law

Use the fixed original nearest-neighbor model at `beta_c` and let `mu` be its infinite-volume free state. Set

\[
A=B_R,\qquad\Lambda=B_{2R},\qquad S=\sum_{x\in A}\sigma_x,
\qquad V=\operatorname{Var}_{\mu}(S),\qquad s=\sqrt V.
\]

Let `mu_Lambda^f` be the zero-field free Ising law in `Lambda`. For `x in Lambda`, let `d_out(x)` be the number of its nearest neighbors outside `Lambda`, and put

\[
H=\beta_c\sum_{x\in\Lambda}d_{\rm out}(x)\sigma_x,
\qquad
\rho_\lambda(d\sigma)=
\frac{e^{\lambda H}}{\mu_\Lambda^{\rm f}(e^{\lambda H})}
\mu_\Lambda^{\rm f}(d\sigma),\qquad0\le\lambda\le1.
\tag{BR3}
\]

At `lambda=1`, each actual exterior neighbor has been replaced by its prescribed plus spin, so `rho_1` is exactly the ordinary plus law on `B_(2R)`. No inner shell has been fixed. At `lambda=0` the block mean is zero. Define

\[
m_\lambda=\rho_\lambda(S),\qquad m_1=m_R^{\rm blk},
\qquad u_R=m_1/s.
\]

The denominator remains the infinite-volume free variance `V`, not the variance of either finite-box endpoint.

For independent standard Gaussian `Z`, let `q_lambda` be the density of

\[
Y=S+2sZ.
\]

Its score and Fisher information are

\[
b_\lambda(y)=\partial_\lambda\log q_\lambda(y)
=\rho_\lambda(H\mid Y=y)-\rho_\lambda(H),
\quad
I_\lambda=\int b_\lambda(y)^2q_\lambda(y)\,dy,
\quad
L_R^{\rm fin}=\int_0^1\sqrt{I_\lambda}\,d\lambda.
\tag{BR4}
\]

This replaces the hard-source tail by an exact bounded parameter interval. It does not by itself bound the size of the information on that interval.

## 3. Uniform concentration along the path

The published input used beyond the source note is Ding--Song--Sun, Corollary 1.3: on any finite ferromagnetic Ising graph, at arbitrary inhomogeneous external field `g`, including mixed signs,

\[
\operatorname{Cov}_{g}(\sigma_x,\sigma_y)
\le\langle\sigma_x\sigma_y\rangle_{0}.
\tag{BR5}
\]

For any real `z`, tilting `rho_lambda` by `exp(z S)` still gives a ferromagnetic model with possibly mixed-sign external fields. Summing BR5 with the nonnegative block weights and then using free-volume monotonicity gives

\[
\operatorname{Var}_{\rho_{\lambda,z}}(S)
\le\operatorname{Var}_{\mu_\Lambda^{\rm f}}(S)\le V.
\tag{BR6}
\]

The second derivative of `log rho_lambda(exp(z S))` is the variance on the left. Integrating twice from `z=0` proves the centered, two-sided bound

\[
\boxed{
\log\rho_\lambda\big(e^{z(S-m_\lambda)}\big)
\le\tfrac12 Vz^2\quad(z\in\mathbb R).
}
\tag{BR7}
\]

In particular,

\[
\rho_\lambda(S-m_\lambda\ge sr)\le e^{-r^2/2},
\qquad
\rho_\lambda(S-m_\lambda\le-sr)\le e^{-r^2/2}
\quad(r\ge0).
\tag{BR8}
\]

GHS alone supplies the variance bound at nonnegative fields, but it is not the justification for arbitrary negative block-source perturbations. BR5 is used explicitly for that step.

Since `H` is increasing, FKG shows that the law of `S` is stochastically nondecreasing in `lambda`. Equivalently, for every real `x`, its cumulative distribution `F_lambda(x)` is nonincreasing. The mean `m_lambda` is therefore continuous and nondecreasing.

## 4. A scalar compression lemma

The following argument applies to any family `P_t` with common finite support in the real line whose atom probabilities are `C^1` on each compact parameter interval. The source families used here are analytic on every finite parameter interval. Assume:

1. `P_t` is stochastically nondecreasing;
2. writing `m_t=P_t(X)`, every centered law is sub-Gaussian with variance proxy `s^2`;
3. `m_t` has finite total displacement.

Let `q_t=P_t*N(0,4s^2)` and let `I_t=int (partial_t q_t)^2/q_t`. The claim is that, on every parameter interval whose mean displacement is at most `s`,

\[
\int\sqrt{I_t}\,dt\le C_4<10.
\tag{BR9}
\]

The constant does not depend on the number of atoms, the parameter duration, or the range of the support.

### 4.1 Positive flux

Set

\[
J_t(x)=-\partial_tF_t(x)\ge0.
\]

The support is fixed, so this is a piecewise constant nonnegative function of `x`. Integration by parts gives

\[
\partial_tq_t(y)
=-\int_{\mathbb R}k_{4s^2}'(y-x)J_t(x)\,dx,
\qquad
\int J_t(x)\,dx=m_t',
\tag{BR10}
\]

where `k_v` is the centered Gaussian density with variance `v`. For `t_0<t_1`, positivity also gives the exact time-integrated identity

\[
\int_{t_0}^{t_1}J_t(x)\,dt
=F_{t_0}(x)-F_{t_1}(x).
\tag{BR11}
\]

This identity is the reason that repeated changes of the distribution shape cannot accumulate an uncontrolled cost inside one short mean interval.

### 4.2 Gaussian kernel norm

Jensen's inequality and `Var_(P_t) X<=s^2` imply

\[
q_t(y)
=k_{4s^2}(y-m_t)
\mathbb E_t\exp\!\left(
\frac{(y-m_t)(X-m_t)}{4s^2}
-\frac{(X-m_t)^2}{8s^2}\right)
\ge e^{-1/8}k_{4s^2}(y-m_t).
\tag{BR12}
\]

For `d=x-m`, direct Gaussian integration gives

\[
\int_{\mathbb R}
\frac{k_{4s^2}'(y-x)^2}{k_{4s^2}(y-m)}\,dy
=\frac{4s^2+d^2}{16s^4}
\exp\!\left(\frac{d^2}{4s^2}\right).
\tag{BR13}
\]

Define the even function

\[
w(r)=\frac{e^{1/16}}2
\sqrt{1+\frac{r^2}{4}}\,e^{r^2/8}.
\]

Minkowski's integral inequality, BR10, BR12 and BR13 now yield

\[
\sqrt{I_t}
\le\frac1s\int J_t(x)
w\!\left(\frac{x-m_t}{s}\right)\,dx.
\tag{BR14}
\]

All terms here refer to unconditioned scalar laws and Gaussian kernels. No correlation inequality is applied to a law conditioned on `Y=y`.

### 4.3 One mean interval

Suppose `m_(t_1)-m_(t_0)<=s`, and let `c` be the midpoint of the two endpoint means. Put `z=(x-c)/s`. For every intermediate `t`,

\[
|x-m_t|/s\le|z|+\tfrac12.
\]

At the two endpoints, the sub-Gaussian tail bound gives

\[
0\le F_{t_0}(x)-F_{t_1}(x)
\le\exp\!\left[-\tfrac12\big((|z|-\tfrac12)_+\big)^2\right].
\tag{BR15}
\]

For `z<-1/2`, use the left tail of the first endpoint; for `z>1/2`, use the right tail of the second endpoint; between them use the bound one. Integrating BR14 and using BR11 therefore proves BR9 with

\[
C_4=
2\int_0^\infty
w(z+\tfrac12)
\exp\!\left[-\tfrac12\big((z-\tfrac12)_+\big)^2\right]dz.
\tag{BR16}
\]

This integral is finite. For an explicit coarse numerical bound, use
`sqrt(1+(z+1/2)^2/4)<=5/4+z/2`. On `z>=1/2`, the combined exponent, including the `exp(1/16)` in `w`, is

\[
\frac1{16}+\frac{(z+1/2)^2}{8}-\frac{(z-1/2)^2}{2}
=\frac{11}{48}-\frac38(z-\tfrac56)^2.
\]

It follows that

\[
C_4\le
\tfrac34e^{3/16}
+e^{11/48}\left(\tfrac53\sqrt{\frac{8\pi}{3}}+\tfrac43\right)
<10.
\tag{BR17}
\]

The value ten is only a convenient universal constant.

## 5. Proof of the Fisher equivalence

Apply the compression lemma to `rho_lambda`. If `u_R>0`, partition the parameter path at the mean levels `0,s,2s,...,m_1`. There are `ceil(u_R)` intervals, each satisfying BR9. Consequently,

\[
L_R^{\rm fin}\le C_4\lceil u_R\rceil\le10(1+u_R).
\tag{BR18}
\]

If `u_R=0`, stochastic order and equal endpoint means force all scalar laws to agree, so the length is zero.

For the reverse inequality, differentiate the mean and use the score from BR4:

\[
m_\lambda'
=\operatorname{Cov}(Y,b_\lambda(Y))
\le\sqrt{\operatorname{Var}(Y)I_\lambda}
\le\sqrt{5V I_\lambda}.
\tag{BR19}
\]

Integration gives `u_R<=sqrt(5)L_R^fin`.

Exactly the same proof applies to the genuine exterior-layer family

\[
\mu_t(d\sigma)=\frac{e^{tS_T}}{\mu(e^{tS_T})}\mu(d\sigma),
\qquad0\le t<\infty,
\quad T=\partial_{\rm ext}B_{2R},
\tag{BR20}
\]

with `Y=S+2sZ`. Its score is `E_t(S_T|Y)-E_t S_T`. To justify BR7 in this infinite-volume family, first exhaust by finite free boxes containing `A` and `T`. Apply BR5 with the finite sources `t S_T+z S`, dominate each zero-field covariance by its infinite-volume free counterpart, and pass to the limit. Finite support of `S` and `S_T` makes all source tilts and derivatives continuous under this limit.

As `t` tends to infinity, the measure conditions the finite layer `T` to plus; the nearest-neighbor Markov property gives the ordinary plus law inside `B_(2R)`. The conditioning event has positive probability by finite energy. Apply BR9 to finite mean intervals and then let the final time tend to infinity. Positivity of the length integral and continuity of the endpoint scalar law justify this limit. This proves the second pair of inequalities in BR1 without an area-dependent hard-source-tail estimate.

## 6. Relation to the original diagnostic

The noise variance is fixed once and for all at `4V`, and remains independent of source strength, radius, or the plus-law variance. It belongs only to the information diagnostic. No Gaussian variable is inserted into the Ising field whose scaling limit is sought.

For either source path, adding an independent Gaussian of variance `3V` to the SB20--SB23 observation is a source-independent channel. Conditional expectation of the score therefore gives

\[
I_t^{(4V)}\le I_t^{(V)}.
\tag{BR21}
\]

Thus the original `V`-noise Fisher-length hypothesis implies the modified one. The converse for the original path length has not been proved here. In the kernel argument, replacing `4V` by `V` removes the strict Gaussian tail margin in BR16; its displayed upper bound then fails to be integrable. This is a limitation of the argument, not a counterexample to an original-noise equivalence.

Combining BR1 with the source note gives the exact equivalence, with no further Ising estimate required,

\[
\sup_Ru_R<\infty
\quad\Longleftrightarrow\quad
\sup_RL_R^{\rm fin}<\infty
\quad\Longleftrightarrow\quad
\sup_RL_R^{\rm ext}<\infty.
\tag{BR22}
\]

Every assertion remains valid with `R` restricted to any specified set of radii. This does not construct a set intersecting the pressure-record scales.

## 7. Exact quadratic budget for plus pins

Enumerate the actual exterior layer as `T={y_1,...,y_n}` in any order. Let `tau_j` be `mu` conditioned on `sigma_(y_1)=...=sigma_(y_j)=+1`, and set

\[
a_j=\tau_j(S),\quad v_j=\operatorname{Var}_{\tau_j}(S),\quad
r_j=\tau_{j-1}(\sigma_{y_j}),\quad
c_j=\operatorname{Cov}_{\tau_{j-1}}(S,\sigma_{y_j}),\quad
\delta_j=a_j-a_{j-1}.
\]

Conditioning a binary spin directly gives

\[
\delta_j=\frac{c_j}{1+r_j}\ge0.
\tag{BR23}
\]

Let `kappa_j=kappa_(tau_(j-1))(S,S,sigma_(y_j))`. Expanding the conditional second moment and subtracting the square of the conditional mean yields the exact identity

\[
v_j=v_{j-1}+\frac{\kappa_j}{1+r_j}-\delta_j^2.
\tag{BR24}
\]

Every partial plus conditioning is a limit of nonnegative fields on the original ferromagnetic graph. GHS, summed with the positive weights of `S`, therefore gives `kappa_j<=0`. Summing BR24 proves

\[
\boxed{
\sum_{j=1}^n\delta_j^2
+\sum_{j=1}^n\frac{-\kappa_j}{1+r_j}
=V-\operatorname{Var}_{\nu_R}(S)\le V,
\qquad
\sum_{j=1}^n\delta_j=m_R^{\rm blk}.
}
\tag{BR25}
\]

In particular, for every `epsilon>0`, at most `epsilon^(-2)` steps can have `delta_j>=epsilon sqrt(V)`, uniformly in `R` and in the pin ordering. The identity also holds for every prefix or subset of the boundary layer.

The unresolved aggregation is explicit: BR25 is a quadratic budget, whereas `u_R` is the normalized sum of all increments. Cauchy--Schwarz alone only gives `u_R<=sqrt(n)`, with `n` of order `R^2`. The number of individually strong steps being bounded does not bound the collective effect of many weak steps. A claimed compression of the full boundary state cannot be inferred from BR25 without an additional geometric estimate.

## 8. Research consequence

The finite path BR3 is a bounded-source interface for future response estimates; it reaches the exact ordinary plus law and preserves the required infinite-free denominator. BR22 shows that, after harmless fixed diagnostic smoothing, bounding projected Fisher length is mathematically the same unresolved task as bounding the plus mean. The quadratic pin identity offers an exact decomposition of any attempted bound into individual response and a third-cumulant variance-loss budget.

The next useful input must control the aggregation of boundary influence across a real annulus, either directly in the FK geometry or through a source-response estimate with constants uniform in radius. Neither source smoothing nor GHS variance control supplies that input. Existing pressure and record-selection implications can be applied only after the relevant radii have been controlled.

## Source ledger

- [`scalar-boundary-entropy.md`](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md), SB1--SB24: definitions, ordinary plus-box endpoint, pressure bridge, FK quantile equivalence, and original projected-score construction. Its uniform mean and Fisher premises are not adopted as proved statements.
- Jian Ding, Jian Song, Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, Probability Theory and Related Fields 186 (2023), 477--492; [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243), Corollary 1.3, equation (1.4). The exact arbitrary-field hypothesis was read in the [primary PDF](https://arxiv.org/pdf/2107.09243). It is used only for BR5--BR8 and their finite-volume-limit version.
- R. B. Griffiths, C. A. Hurst, S. Sherman, *Concavity of magnetization of an Ising ferromagnet in a positive external field*, Journal of Mathematical Physics 11 (1970), 790--795. Its nonpositive third-cumulant inequality is the same actual-model input used in SB3 and is used for BR24--BR25.
- The scalar flux lemma BR9--BR17, its application BR18--BR22, and the pin algebra BR23--BR25 are derived in full in this note. They make no use of a scaling exponent, an FK box-crossing theorem, Gaussianity of a scaling limit, or independent-annulus multiplication.
