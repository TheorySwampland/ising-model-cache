# Sparse separators disappear from field observables while preserving local source structure

Date: 2026-10-27 (America/Los_Angeles). Continuation from main 9511aeb7d09e57e4bb755330e9caa0b088659833. The complete unit ENTRY.md was reread. This note gives forward derivations in the prescribed infinite critical nearest-neighbor free state. It uses the original infrared and Gaussian-flow estimates already sourced in conditional-fluctuation.md; no additional critical exponent is assumed.

The companion [separator-flow.md](separator-flow.md) owns the exact conditional factorization, local retained density and uniform-record reconstruction. This note controls the extra separator variables as actual observables and shows how ordinary positive block sums preserve the original source inequalities. These are complementary statements: small separator observables do not permit discarding their role in the zero-source effective law.

## 1. Results and scope

Write b=b(a)=P^{-1}(a^3), so b<=C a^(9/4). Partition Z^3 into half-open cubes B=m z+{0,...,m-1}^3, with m a positive integer and ell=am<=1. Define the coordinate separator
\[
S_m=\{x\in\mathbb Z^3:\ x_i\in m\mathbb Z
       \text{ for at least one }i\},
\qquad I_B=B\setminus S_m.
\tag{SO1}
\]
For a real Schwartz f, put
\[
X_a(f)=b\sum_x f(ax)\sigma_x,\qquad
W_{a,m}(f)=b\sum_{x\in S_m}f(ax)\sigma_x.
\tag{SO2}
\]

The first result is an actual-law subGaussian estimate:
\[
\boxed{
E e^{tW_{a,m}(f)}
\le \exp\!\left(\frac12 C_f t^2
                       \frac{b^2a^{-5}}{m^2}\right).
}
\tag{SO3}
\]
Consequently its L^p norm, for every fixed finite p, is at most
\[
C_{p,f}\rho_a,\qquad
\rho_a=\frac{b a^{-5/2}}m
       =\frac{b a^{-3/2}}{\ell}
       \le C\frac{a^{3/4}}\ell.
\tag{SO4}
\]
In particular, ell comparable to a^theta makes separator observables disappear for every 0<theta<3/4. This is stronger than the deterministic coefficient-sum window theta<1/4 in the companion note. It uses the actual original law and does not hold uniformly under arbitrary retained-record reweighting.

Retain all separator spins and only one interior magnetization
\[
T_B=\sum_{x\in I_B}\sigma_x
\]
per block. Set
\[
\bar f_B=|B|^{-1}\sum_{x\in B}f(ax),\qquad
\Psi_{a,m}(f)=b\sum_B\bar f_B T_B.
\tag{SO5}
\]
The second result is
\[
\boxed{
\|X_a(f)-\Psi_{a,m}(f)\|_{L^p(\mu)}
\le C_{p,f}(\alpha_a+\rho_a),\qquad
\alpha_a=b a^{-5/2}\ell^2
          \le C a^{-1/4}\ell^2.
}
\tag{SO6}
\]
Both scales come with subGaussian bounds. At the convenient dyadic choice ell comparable to a^(1/3),
\[
\boxed{
\alpha_a+\rho_a=O(a^{5/12}).
}
\tag{SO7}
\]
The same bound transfers every fixed mixed moment and fixed cumulant of the field.

For a fixed finite real smooth source, let mu_X and mu_Psi be its true full-spin tilts by X and by the corresponding Psi. Then
\[
\boxed{
D(\mu_X\|\mu_\Psi)+D(\mu_\Psi\|\mu_X)
\le C(\alpha_a+\rho_a)^2,\qquad
\|\mu_X-\mu_\Psi\|_{\rm TV}
\le C(\alpha_a+\rho_a).
}
\tag{SO8}
\]
At ell comparable to a^(1/3), the rates are O(a^(5/6)) and O(a^(5/12)). The coarse source depends only on the block magnetizations. Its retained law still includes the separator spins as auxiliary variables and has the exact local specification from separator-flow.

## 2. Counting the sparse planes

For every lattice center x and r>=1,
\[
|S_m\cap B_r(x)|
\le C\left(\frac{r^3}{m}+r^2+1\right).
\tag{SO9}
\]
Indeed each of the three plane families contributes at most
C(1+r/m)(1+r)^2 sites. Intersections are harmless for the upper bound.

Let q_s(f)=sup_y (1+|y|)^s |f(y)| with s>3. Summing over dyadic annuli centered at zero gives
\[
\sum_{y\in S_m}|f(ay)|
\le C_s q_s(f)\left(\frac{a^{-3}}m+a^{-2}\right)
\le C_s q_s(f)\frac{a^{-3}}m,
\qquad am\le1.
\tag{SO10}
\]
For example the count in a ball of radius 2^j/a is at most
C(2^(3j)a^(-3)/m+2^(2j)a^(-2)), and its Schwartz weight is at most C_s 2^(-sj). The bounded inner ball is covered by the same count.

Uniformly in the lattice center x,
\[
\boxed{
\sum_{y\in S_m}\frac{|f(ay)|}{1+|x-y|}
\le C_s q_s(f)\frac{a^{-2}}m.
}
\tag{SO11}
\]
For distances at most a^(-1), use ||f||_infinity and (SO9), summing dyadic shells. The result is at most C(a^(-2)/m+a^(-1)). For larger distances, the inverse-distance factor is at most a, and (SO10) supplies C a^(-2)/m. Since m<=a^(-1), the a^(-1) term is absorbed.

These arguments also apply to coefficients F_a(y) satisfying
|F_a(y)|<=C(1+|ay|)^(-s), without requiring smoothness of F_a. In particular they apply to the blockwise constants F_a(y)=bar f_(B(y)), because ell<=1 makes points in one physical block uniformly comparable in that weighted bound.

## 3. Covariance, moments and exponential bounds for the separator field

Use the actual infrared bound
\[
0\le G(x-y)\le C(1+|x-y|)^{-1}.
\]
Equations (SO10)--(SO11) imply
\[
\begin{aligned}
E W_{a,m}(|f|)^2
&=b^2\sum_{x,y\in S_m}|f(ax)f(ay)|G(x-y)\\
&\le C_s q_s(f)^2\,b^2
       \left(\frac{a^{-3}}m\right)
       \left(\frac{a^{-2}}m\right).
\end{aligned}
\tag{SO12}
\]
Here W(|f|) denotes the linear spin sum with the nonnegative coefficient envelope; it does not mean the absolute value of the random variable.

Ordinary GHS, integrated along that nonnegative source ray, gives
\[
E e^{tW(|f|)}
\le \exp\{t^2 E W(|f|)^2/2\}.
\tag{SO13}
\]
For signed f, expand the exponential at fixed a. Its series is absolutely convergent because the coefficients are summable. Odd moments vanish by spin flip; every even spin product has nonnegative expectation by GKS. Replacing coefficients by their absolute values therefore bounds E exp(tW(f)) by E exp(|t|W(|f|)). Equations (SO12)--(SO13) prove (SO3), and the standard tail integration proves all the stated L^p estimates.

Thus the improvement over the deterministic separator estimate is paid by correlations of the original model, without any assumption about the conditional Ising models inside blocks.

## 4. Deleting just the separator part of a finite source

Let X be any fixed finite real linear combination of the original smooth sources X_a(f), and let W be its separator part. The same argument supplies a subGaussian scale C rho_a for W. Write Y=X-W and
\[
H(t)=\log E_\mu e^{X-tW},\qquad 0\le t\le1.
\]
These are bounded spin sums at every fixed mesh. Every interpolating source has coefficients dominated by a fixed summable smooth envelope times b. The original arbitrary-source pressure estimate therefore bounds
E exp(2(X-tW)) uniformly in a,t. Jensen and spin flip give E exp(X-tW)>=1. Hence
\[
H''(t)=\operatorname{Var}_{X-tW}(W)
\le E_{X-tW}W^2
\le (E W^4)^{1/2}(E e^{2(X-tW)})^{1/2}
\le C\rho_a^2.
\tag{SO14}
\]
No covariance comparison for mixed-sign fields is used here.

The two relative entropies are the two Bregman remainders of H:
\[
\begin{aligned}
D(\mu_X\|\mu_Y)
 &=H(1)-H(0)-H'(0)
   =\int_0^1(1-t)H''(t)\,dt,\\
D(\mu_Y\|\mu_X)
 &=H(0)-H(1)+H'(1)
   =\int_0^1t H''(t)\,dt.
\end{aligned}
\tag{SO15}
\]
Thus their sum is O(rho_a^2), and total variation is O(rho_a). Differentiating expectations along the same interval and using Cauchy--Schwarz gives an O(rho_a) error for every fixed polynomial of smooth field observables; the original source envelope bounds their tilted moments uniformly.

This deletion conclusion is about original-law finite-source tilts. An arbitrary further separator-record weight could concentrate on atypical plane configurations, so (SO14) is not extended to such a weight.

## 5. From the original field to one scalar observable per block

Define the full-block linear approximation
\[
A_{a,m}(f)=b\sum_B\bar f_B\sum_{x\in B}\sigma_x.
\tag{SO16}
\]
The coefficient remainder r_x=f(ax)-bar f_(B(x)) has zero sum in each block. Smoothness and ell<=1 give
\[
\sum_x r_x^2\le C_f a^{-3}\ell^2.
\]
The internal Neumann inverse on a block has norm at most C m^2 on its mean-zero subspace. Solve its divergence equation separately on each block. The resulting bond flow has squared energy at most
\[
C_f b^2 m^2 a^{-3}\ell^2
=C_f b^2a^{-5}\ell^4=C_f\alpha_a^2.
\tag{SO17}
\]
Original-state Gaussian domination CF13, already used in RG32--RG36, makes X-A subGaussian with this scale, up to the fixed beta_c constant.

The exact difference between (SO16) and the interior-block observable (SO5) is
\[
\overline W_{a,m}(f)
=b\sum_{x\in S_m}\bar f_{B(x)}\sigma_x.
\tag{SO18}
\]
The weighted-envelope extension after (SO11) makes this field subGaussian at scale C_f rho_a. Since
\[
X_a(f)-\Psi_{a,m}(f)
=(X_a(f)-A_{a,m}(f))+\overline W_{a,m}(f),
\tag{SO19}
\]
Holder combines the two exponential bounds, proving (SO6) with a subGaussian scale C_f(alpha_a+rho_a).

Every fixed mixed moment difference is a sum of products with at least one factor of (SO19); Holder and the original uniform moment bounds give O(alpha_a+rho_a). The approximating fields inherit uniform moments by the same inequality. Cumulants are finite polynomials in those moments, so the same error applies to each fixed cumulant.

For the full-spin source-tilt comparison, apply the argument of Section 4 to delta=X-Psi in place of W. Both X and Psi are original linear spin sources. All convex interpolants have coefficient envelopes bounded by fixed weighted Schwartz envelopes times b, even though the coefficients of Psi are blockwise constant and vanish on S_m. The arbitrary-source pressure bound therefore supplies the exponential estimates used in (SO14). This proves (SO8).

The choice ell comparable to a^(1/3) balances the original-law scales
alpha_a<=C a^(-1/4)ell^2 and rho_a<=C a^(3/4)/ell. Both become O(a^(5/12)). Choosing m as a dyadic integer within a fixed factor of a^(-2/3) preserves every bound and permits exact nesting. No different mesh subsequence is selected.

## 6. Combining observable deletion with uniform-record reconstruction

The companion separator-flow note proves, for degree k and a dyadic hierarchy ending at ell,
\[
0\le S\le\Lambda_a,\qquad
\Lambda_a=C_f b^2a^{-6}\ell^{2k+5}
          \le C_f a^{-3/2}\ell^{2k+5},
\tag{SO20}
\]
where S is the sum of the exact per-layer conditional logarithmic source corrections. It also proves the full-spin reconstruction density
\[
\frac{d\widetilde\mu_X}{d\mu}
=\frac{e^{X-S}}{E e^{M_J}}.
\]
The bound (SO20) is pointwise on every feasible record. It persists under arbitrary integrable terminal-record reweightings.

The terminal separator source W is Q_J-measurable. Subtracting W from X therefore subtracts W from every M_j but leaves every increment D_j=M_j-M_(j+1), every w_j and the sum S unchanged. Thus the source reconstruction for Y=X-W satisfies
\[
\frac{d\widetilde\mu_Y}{d\mu_X}
=\frac{e^{-W-S}}{E_{\mu_X}e^{-W-S}}.
\tag{SO21}
\]
This identifies the two approximation errors on the same complete spin space.

For a direct entropy estimate interpolate by densities proportional to
exp(X-tW-tS) relative to mu, for 0<=t<=1. Its denominator is at least
e^(-Lambda_a)E exp(X-tW)>=e^(-Lambda_a).
For Lambda_a<=1 the numerator estimate in (SO14) still gives E_t W^2<=C rho_a^2; also Var_t S<=Lambda_a^2/4. Hence
\[
\operatorname{Var}_t(W+S)\le C(\rho_a^2+\Lambda_a^2).
\]
The two Bregman identities now imply
\[
\boxed{
D(\mu_X\|\widetilde\mu_Y)
+D(\widetilde\mu_Y\|\mu_X)
\le C(\rho_a^2+\Lambda_a^2),\quad
\|\mu_X-\widetilde\mu_Y\|_{\rm TV}
\le C(\rho_a+\Lambda_a).
}
\tag{SO22}
\]
Fixed polynomial observable differences are O(rho_a+Lambda_a) by the same tilted-moment interpolation.

With k=0, the uniform-record correction tends to zero for theta>3/10, and the original-law separator observable tends to zero for theta<3/4. There is therefore a nonempty window using only block magnetizations:
\[
\boxed{\frac3{10}<\theta<\frac34,\qquad k=0.}
\tag{SO23}
\]
At theta=3/8, rho_a and Lambda_a are both O(a^(3/8)). Equation (SO22) has KL error O(a^(3/4)) and TV error O(a^(3/8)) for the reconstructed source with its separator term deleted.

There are two useful choices, which serve different estimates:

| Choice, always k=0 | Actual block-observable error alpha+rho | Uniform-record correction Lambda | Consequence |
|---|---|---|---|
| theta=1/3 | O(a^(5/12)) | O(a^(1/6)) | Strong original-law scalar-block and source-tilt approximation, with vanishing all-record source corrections |
| theta=3/8 | O(a^(3/8)) | O(a^(3/8)) | Balanced bound for the complete reconstruction after deleting its terminal separator source |

The deterministic arbitrary-record separator deletion in the companion note has its own smaller window and uses higher moments. The original-law improvements here must not be promoted to that stronger uniformity.

## 7. Exact preservation of positive-source inequalities

The retained vector consists of individual separator spins and the interior sums T_B. It is a positive linear image of the original spin vector. In finite volume, for any retained source lambda,
\[
\sum_{i\in S_m}\lambda_i\sigma_i+\sum_B\lambda_B T_B
=\sum_x h_x(\lambda)\sigma_x,
\quad
h_x(\lambda)=
\begin{cases}
\lambda_x,&x\in S_m,\\
\lambda_B,&x\in I_B.
\end{cases}
\tag{SO24}
\]
Nonnegative retained sources produce nonnegative original site fields. Infinite summable sources follow by deterministic coefficient truncation.

Consequently the unconditioned retained law inherits the original GKS and GHS inequalities for these coordinates: every retained derivative is a sum of the corresponding original derivative with nonnegative coefficients. In particular its third mixed source derivatives are nonpositive throughout the nonnegative source cone. A nonnegative linear combination of the retained coordinates is still a nonnegative weighted original Ising spin sum, so its finite-volume Lee--Yang property and the real-axis cumulant inequalities used here remain valid.

This is an exact source statement even though the effective retained density has multispin interactions and local feasibility constraints. It does not require representing that density as another pairwise Ising Hamiltonian.

The nesting is also positive: a parent interior magnetization is the sum of its child interior magnetizations and those finer separator spins which lie in the parent interior; a parent separator spin is a retained finer separator spin. Thus the next retained vector is a positive linear image of the previous one. The source-inequality inheritance is stable through the entire hierarchy.

Conditioning on an arbitrary fixed separator configuration is different. Its induced fields can have both signs, so ordinary GHS is not asserted for every such conditional block law. The uniform-record estimates in separator-flow instead use bounded conditional ranges and independence, which remain valid for those records.

## 8. Transfer of the positive pin diagnostic

Let f>=0 be a fixed compact smooth test. Both X=X_a(f) and Psi=Psi_(a,m)(f) are nonnegative weighted original spin sums. Their coefficients have maximum at most C_f b, and their variances are uniformly bounded. The identity CN3 therefore applies to each:
\[
-\kappa_4(Z)=\mathcal R(Z)+\mathcal K(Z),\qquad
\mathcal K(Z)=\sum_i w_i[-\kappa_3(Z\mid\sigma_i=+)],
\quad Z=\sum_iw_i\sigma_i.
\tag{SO25}
\]
The public-GHS regression estimate CN16, with the same maximal coefficient control, gives
\[
0\le\mathcal R(X),\mathcal R(\Psi)
\le C_f(a^3/b)^2=o(1).
\tag{SO26}
\]
The constant is uniform in m with ell<=1. This estimate uses bounded variances, the original positive source structure and M(Cb)<=C a^3/b; it does not require a smooth coefficient at each lattice site.

Together with the fourth-cumulant comparison from Section 5,
\[
\boxed{
|\mathcal K(X)-\mathcal K(\Psi)|
\le C_f(\alpha_a+\rho_a)+C_f(a^3/b)^2.
}
\tag{SO27}
\]
At ell comparable to a^(1/3), its first error is O(a^(5/12)); no fixed power is assigned to the second error.

Thus a positive pin-budget lower bound, if obtained for these local retained block observables, would transfer to the original field and conversely. All the conditional cumulants in (SO25) still refer to the original Ising law with one original spin pinned; no Lee--Yang or GHS theorem for an arbitrary nonlinear predictor is assumed.

## 9. Constructive meaning and remaining obstruction

At every fixed mesh, the companion separator construction supplies a truly local retained specification and local backward kernels. This note shows that the separator variables can be absent from the displayed continuum observable and its local block source, with errors tending to zero on every real mesh. Only the interior block magnetizations are needed for those observables, and their positive-source inequalities survive exactly.

The separator variables remain in the zero-source retained measure. Integrating them out is not justified by their small linear field contribution: it can recreate long-distance dependence among the block magnetizations. The exact retained interaction has a growing boundary state space, local hard constraints and no proved mesh-uniform small interaction norm. These features still obstruct a controlled critical fixed-point construction.

No lower bound for K, no noncollapse theorem, no fixed pure-power amplitude, no unique non-Gaussian full-mesh limit and no special conformal covariance is obtained by the approximation alone.

## Dependency record

* conditional-fluctuation.md, CF13 and CF21: original-state Gaussian domination and block-Neumann flow; the real-space infrared bound for the actual infinite critical free state.
* replica-geometry.md, RG32--RG36: the explicit block mean correction and summable Schwartz implementation of that flow.
* source-growth.md: arbitrary-source pressure domination and uniform moments at b=P^{-1}(a^3).
* separator-flow.md: exact local conditional factorization, nested records and pointwise accumulated source correction (SO20).
* conditional-nonlinearity.md, CN3 and CN12--CN16: the positive scalar pin identity and disappearing regression term.
* All sparse-plane counts, observable estimates, entropy interpolations, the two scale choices and positive-linear inheritance above are direct deductions written here.

This is an exploratory written derivation, not an independently reviewed or formally verified proof, and no historical-priority claim is made.

