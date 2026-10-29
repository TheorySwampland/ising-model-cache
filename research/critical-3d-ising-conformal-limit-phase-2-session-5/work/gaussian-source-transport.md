# Physical source transport and the failure of weak action densities

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration
after `64f94979ed2fff7b8623f0e20c02447b33f4c6db`, with refreshed source
snapshot `82d9df67e7ada7d8c56190158f78e12aea6f51d0`.
The complete unit entry and root guide were reread. Other units are
read only. This note contains author derivations, not independent
review, a literature-priority claim, or a solution of the original
conformal-limit problem.

## 1. Outcome

There are two complementary conclusions.

First, the Gaussian block map has an exact source transport rule
which includes the change in observation noise. It supplies a
source-weighted Hellinger metric that is nonincreasing under the
correct physical source pullback. Smallness in that metric controls
the naturally observed physical source family, its generating
functional, and all fixed orders of its magnetic response. The
constants can be independent of the number of observed lattice
variables when the chosen physical probes have uniformly bounded
DSS source budgets.

Second, small specific relative entropy and small specific relative
Fisher information do not supply this source control. An explicit
counterfamily consists of independent cubes whose laws are the
**actual Gaussian Ising marginals**. It has a positive complete
finite-range action, asymptotically vanishing entropy density, and,
at almost every one fixed noise variance along a geometric sequence,
vanishing Fisher density. It also retains the original sub-Gaussian
upper bound for every linear source. Nevertheless its
variance-normalized macroscopic field converges to zero while the
actual field has nonzero subsequential limits.

Thus a full action can be close in both of the current information
densities while losing even the quadratic physical response. This
counterfamily is periodic; no claim is made that the translation-
averaged interaction constructed in the companion action note has
the same field collapse.

## 2. The exact physically sourced observation family

Work in a finite output space `R^d`. Let

\[
P=\mathcal L(X+\tau Z),\qquad \tau>0,
\tag{GT1}
\]

where Z is standard Gaussian independent of a latent vector X.
In the actual application X consists of variance-normalized Ising
block magnetizations. Define

\[
Z_P(t)=E_Pe^{t\cdot Y},\qquad
G_P(t)=e^{-\tau^2|t|^2/2}Z_P(t).
\tag{GT2}
\]

For the Gaussian convolution GT1, `G_P(t)=E e^(t dot X)` is the
physical latent source functional. All expressions below are used
where their finite exponential moments exist; bounded Ising block
variables satisfy this for every finite real source.

Let `P^t` denote the ordinary exponential tilt of the output by
`exp(t dot Y)`, and let `T_v` mean deterministic translation by v.
The natural observation of the physically tilted latent law is

\[
\boxed{\mathcal C_tP:=T_{-\tau^2t}P^t.}
\tag{GT3}
\]

To prove this, write p for the density of P. Completing the square
inside its Gaussian convolution gives

\[
\begin{split}
p^{\rm phys}_t(y)
&=G_P(t)^{-1}\int e^{t\cdot x}\varphi_\tau(y-x)\,d\mu_X(x)\\
&=G_P(t)^{-1}e^{t\cdot y+\tau^2|t|^2/2}
                    p(y+\tau^2t).
\end{split}
\tag{GT4}
\]

This is exactly the density in GT3. Tilting only the output without
the translation produces a different joint experiment, with shifted
observation noise. No such shift is omitted here.

The operation `C_t` is also a well-defined positive probability-law
operation on any output law with the required exponential moments,
even if that law has no positive deconvolution by the Gaussian.
In that case it is a specified source surrogate, rather than an
asserted underlying spin tilt. Direct calculation gives

\[
\mathcal C_u\mathcal C_tP=\mathcal C_{u+t}P.
\tag{GT5}
\]

If an approximate output law has a complete finite-range log density,
GT4 changes its arguments by a deterministic source shift and adds
one-site linear terms. Its interaction supports do not grow. A
positive latent-spin interpretation is a separate issue, but the
complete sourced output density is defined without truncation.

### Physical source derivatives of the complete action

Let `ell=log p`. Equation GT4 reads

\[
\log p^{\rm phys}_t(y)
 =\ell(y+\tau^2t)+t\cdot y+\tfrac12\tau^2|t|^2
      -\log G_P(t).
\tag{GT6}
\]

At zero source,

\[
\left.\nabla_t\log p^{\rm phys}_t(y)\right|_{t=0}
 =y-E_PY+\tau^2\nabla\ell(y).
\tag{GT7}
\]

For GT1, Tweedie's elementary Gaussian identity turns this into
`E[X|Y=y]-EX`, the actual physical magnetic score. The second
source derivative is

\[
\tau^4\nabla^2\ell(y)+\tau^2I
      -\nabla^2\log G_P(0)
 =\operatorname{Cov}(X\mid Y=y)-\operatorname{Cov}(X).
\tag{GT8}
\]

For higher orders the formula is `tau^(2k) nabla^k ell` minus the
corresponding global latent cumulant; the Gaussian polynomial has
no derivatives of order greater than two. These identities concern
the whole observed density, including every spatial interaction.

For two centered output laws P,Q with the same tau, put
`delta=grad log p-grad log q`. Their zero-source scores in direction
w differ by

\[
S_w^P-S_w^Q=\tau^2 w\cdot\delta,
\qquad
E_P|S_w^P-S_w^Q|^2
 =\tau^4 w^{\mathsf T}E_P[\delta\delta^{\mathsf T}]w.
\tag{GT9}
\]

For noncentered laws there is also the explicit mean difference in
GT7. The expression in GT9 is a source-score defect under P; it is
not the difference of the two laws' Fisher matrices. A trace per
site controls only an average of the diagonal entries of this
matrix, and does not control its long-wavelength quadratic forms.

## 3. Source transport through the exact Gaussian block map

The finite-window Gaussian RG from GF has the form

\[
\mathcal R:Y\longmapsto AY+\zeta,
\qquad
\zeta\sim N(0,\Sigma),\qquad
\Sigma=\tau^2(I-AA^{\mathsf T})\succeq0.
\tag{GT10}
\]

In the actual block map `AA^T=nu I`, with the known variance
normalization `A=(s_L/s_(bL))` times block summation. Put
`u=A^Tt`. Completing the square in the transition kernel gives

\[
e^{t\cdot y-\tau^2|t|^2/2}K(dy\mid x)
 =e^{u\cdot x-\tau^2|u|^2/2}K_t(dy\mid x),
\tag{GT11}
\]

where `K_t` is the probability kernel
`N(Ax+Sigma t,Sigma)`. The identity is also valid for a degenerate
Gaussian kernel, interpreted on its affine support.

For any P, let the finite unnormalized source measure be

\[
d\widehat P_t(y)=e^{t\cdot y-\tau^2|t|^2/2}\,dP(y).
\tag{GT12}
\]

Then GT11 proves the exact measure identity

\[
\widehat{(\mathcal RP)}_t=K_t\widehat P_{A^{\mathsf T}t},
\qquad
G_{\mathcal RP}(t)=G_P(A^{\mathsf T}t).
\tag{GT13}
\]

Combining this with the translations in GT3 gives a second exact
identity, now for normalized physical source families:

\[
\boxed{
\mathcal R(\mathcal C_{A^{\mathsf T}t}P)
       =\mathcal C_t(\mathcal RP).
}
\tag{GT14}
\]

Indeed, the shift on the left after applying R is
`-tau^2 AA^Tt`; the shift relating the ordinary output tilt to the
tilted-input channel is `-Sigma t`. Their sum is exactly `-tau^2t`.
Thus the physical source is pulled back to the true fine blocks and
the observation correction is paid. All formulas compose through
any finite number of the exact GF steps.

## 4. A source-weighted complete-density metric

Define the square of an unnormalized Hellinger distance by

\[
\mathcal H_{\tau,t}(P,Q)^2
 =e^{-\tau^2|t|^2/2}
   \int e^{t\cdot y}(\sqrt{p(y)}-\sqrt{q(y)})^2\,dy.
\tag{GT15}
\]

The definition does not depend on the chosen common dominating
measure. It compares complete output densities with the same
physical source, and includes the Gaussian source correction.
Its value at zero is the ordinary Hellinger distance.

Hellinger distance between finite unnormalized measures decreases
under a common Markov kernel. To see this directly, write their
input densities as p,q. At each output point, Cauchy--Schwarz gives
`sqrt((Kp)(Kq)) >= K(sqrt(pq))`; the separate masses are preserved.
Subtract twice the integrated affinity from the sum of the masses.
Apply this fact to GT13 to obtain

\[
\boxed{
\mathcal H_{\tau,t}(\mathcal RP,\mathcal RQ)
 \le\mathcal H_{\tau,A^{\mathsf T}t}(P,Q).
}
\tag{GT16}
\]

For a specified set of physical source coefficients T, taking the
supremum gives the corresponding nonexpansive source metric with
the exact pullback set `A^T T`. There is no hidden per-site division
or discarded volume factor. Obtaining a small value of this metric
for a spatially local approximation is an additional estimate;
GT16 alone does not establish it.

### What smallness controls

The masses of the two measures in GT12 are `G_P(t),G_Q(t)`.
The reverse triangle inequality in `L^2` gives

\[
|\sqrt{G_P(t)}-\sqrt{G_Q(t)}|
 \le\mathcal H_{\tau,t}(P,Q).
\tag{GT17}
\]

Suppose P is the actual zero-mean Gaussian observation law. Then
`G_P(t)>=1` by Jensen. If the right side is at most `delta<1`,

\[
G_Q(t)\ge(1-\delta)^2,
\qquad
|\log G_P(t)-\log G_Q(t)|
 \le\frac{2\delta}{1-\delta}.
\tag{GT18}
\]

Normalize the two source measures in GT12. Splitting the difference
of their square-root densities and using GT17 gives Hellinger
distance at most `2 delta/sqrt(G_P(t))`. Since translations preserve
the distance, the naturally sourced observed law and its specified
surrogate obey

\[
\|\mathcal C_tP-\mathcal C_tQ\|_{\rm TV}
 \le2\delta.
\tag{GT19}
\]

For Q which is itself a Gaussian convolution, both sides of GT19
are natural observations of actual latent source tilts. For a
general approximate action, `C_tQ` is the positive sourced
surrogate defined in GT3. No decoder or positive deconvolution is
silently inferred.

### All finite orders of magnetic response

Here is a dimension-controlled formulation for finitely many
physical probes. Let `F(Y)=BY in R^m`, where m is fixed although
the number of output sites may grow. Put

\[
S=\tau^2BB^{\mathsf T},\qquad
G_P^B(\theta)=e^{-\theta^{\mathsf T}S\theta/2}
                  E_Pe^{\theta\cdot F(Y)}.
\tag{GT20}
\]

Assume `||S||op<=S_*`, and on the source box
`[-r-eta,r+eta]^m`, with `eta>0`, suppose

\[
1\le G_P^B(\theta)\le M,
\qquad
\sup_\theta\mathcal H_{\tau,B^{\mathsf T}\theta}(P,Q)
 \le\delta\le\tfrac12.
\tag{GT21}
\]

For every fixed derivative order k, there is a finite constant
depending only on `k,m,r,eta,S_*,M`, such that

\[
\boxed{
\sup_{|\alpha|\le k}\sup_{\theta\in[-r,r]^m}
 \left|\partial^\alpha
       [G_P^B(\theta)-G_Q^B(\theta)]\right|\le C\delta,
}
\]

\[
\boxed{
\sup_{|\alpha|\le k}\sup_{\theta\in[-r,r]^m}
 \left|\partial^\alpha
       [\log G_P^B(\theta)-\log G_Q^B(\theta)]\right|
 \le C'\delta.
}
\tag{GT22}
\]

The constants do not depend on the latent alphabet or the number of
sampled output sites. To prove this, derivatives of
`exp(theta dot F-theta^T S theta/2)` are that exponential times a
polynomial in F of degree at most k, with coefficients bounded on
the stated source box. Write the density difference as
`(sqrt p-sqrt q)(sqrt p+sqrt q)` and apply Cauchy--Schwarz with
the GT15 weight. The first factor is at most delta. For the
second factor, each required polynomial square is bounded by

\[
C_{k,m,r,S_*}\,(1+|F|^{2k})
 \le C_{k,m,r,eta,S_*}
       \sum_{\epsilon\in\{-1,1\}^m}e^{eta\epsilon\cdot F}.
\tag{GT23}
\]

Each expectation in GT23 is an exponential moment at
`theta+eta epsilon`. Its Gaussian correction is bounded by S_*,
and GT17 implies `G_Q^B <= (sqrt(M)+delta)^2` on the enlarged
box. This proves the first estimate. Both generating functions
are bounded below by `1/4`, while their derivatives through order k
are bounded. The finite derivative formulas for a logarithm then
give the second estimate.

For actual Ising magnetic probes, DSS supplies the upper source
bound in GT21 whenever their absolute covariance budgets are
uniform. The field tiling estimates in FE give such budgets for
the variance-normalized Schwartz probes. The matrix S is precisely
their known observation-noise covariance, controlled in the FE
field comparison. Thus GT22 is a usable sufficient criterion for
preserving all fixed mixed moments and nonlinear magnetic
cumulants through a spatial approximation. It does not prove the
smallness premise in GT21.

If Q is a Gaussian convolution with the same noise covariance,
the derivatives in GT22 are its latent moments and cumulants.
Otherwise they are its explicitly noise-corrected response
coefficients. Ordinary output derivatives are controlled as well,
by multiplying both generating functions by the same known
Gaussian factor.

## 5. What a total KL bound would suffice to prove

There is a simpler sufficient criterion when both complete laws
already have the relevant source upper bounds. Suppose P,Q are
centered. To control a target source box `[-r,r]^m`, assume their
chosen finite probe vectors have a uniform exponential-moment
envelope on the doubled box `[-2r-eta,2r+eta]^m`, for some
`eta>0`; a uniform sub-Gaussian bound for every real source is
also sufficient. Suppose moreover that

\[
D(P\Vert Q)\le\varepsilon.
\tag{GT24}
\]

This is the **total finite-window** divergence. Ordinary Hellinger
distance is at most `sqrt(epsilon)`. For a polynomial g times a
source exponential,

\[
\begin{split}
|E_Pg-E_Qg|
&\le\left[\int(\sqrt p-\sqrt q)^2\right]^{1/2}
 \left[2(E_P|g|^2+E_Q|g|^2)\right]^{1/2}\\
&\le C_g\sqrt\varepsilon.
\end{split}
\tag{GT25}
\]

Here squaring `g=polynomial(F) exp(theta dot F)` evaluates the
exponential moment at `2 theta`. The additional eta margin in the
doubled source box absorbs its polynomial factor by exponential
domination as in GT23. The single enlarged box used in Section 4
is not sufficient for this unweighted Hellinger argument. This
gives `O(sqrt(epsilon))` errors for all fixed generating-function
derivatives and cumulants on the target box `[-r,r]^m`, including
the known Gaussian correction. Applying the same
weighted `L1` estimate to `g=exp(theta dot F)` and dividing by the
positive partition functions gives the same order of TV error for
the tilted output families and their translations GT3.

No posterior ferromagnetism of Q is assumed in this sufficient
criterion; the required exponential moment estimates must actually
be established for Q. An entropy **density** bound cannot be
substituted for GT24 without charging the number of sampled sites.
The following actual-model construction shows why this is a
substantial restriction, even if Q does satisfy the source upper
bound.

## 6. A periodic local approximation with small information densities

For the counterfamily it is enough to take the original lattice
scale `L=1`, so

\[
P_t=\mathcal L((\sigma_x+\sqrt t Z_x)_{x\in\mathbb Z^3}),
\qquad t>0,
\tag{GT26}
\]

where the spin law is exactly the prescribed critical free state.
For even n, partition the lattice into the disjoint centered n-cubes
`C_{n,z}=nz+([-n/2,n/2)^3 intersect Z^3)`. Define

\[
Q_{n,t}=\bigotimes_{z\in\mathbb Z^3}(P_t)_{C_{n,z}}.
\tag{GT27}
\]

Thus one draws independent original-spin cube marginals, and then
the same independent Gaussian noises. Every within-cube dependence
is exact. Only dependencies between different cubes are removed.

This centered choice also makes the approximation exact on each
fixed finite window eventually: given a finite set W, one has
`W subset C_(n,0)` for all sufficiently large n, and hence
`(Q_(n,t))_W=(P_t)_W`. Its fixed-window source-weighted distances
are then identically zero for every source. This extra local
property will coexist with the macroscopic failure below.

### A positive complete finite-range action

Let `rho_t` be the one-site law of `sigma_0+sqrt(t)Z`. Its underlying
spin is a symmetric Rademacher variable. At each cube use the
complete factor

\[
\Phi_{C_{n,z}}(y)
 =\log\frac{p_{t,C_{n,z}}(y_{C_{n,z}})}
                 {\prod_{x\in C_{n,z}}\rho_t(y_x)}.
\tag{GT28}
\]

The action consists of these disjoint factors and has range n-1.
Each factor is positive before taking its logarithm and integrates
to one against its product reference. Its Gibbs state is exactly
GT27, with no partition-function approximation.

The factors are also bounded for each n, uniformly in t. Comparing
the original n-cube spin kernel to its isolated free cube costs at
most `12 beta_c n^2` in log likelihood. Comparing the isolated
cube to independent uniform spins costs at most
`2 beta_c` times its number of internal bonds, at most `6 beta_c n^3`.
Both bounds survive marginalizing the exterior and applying local
Gaussian channels. Therefore

\[
\|\Phi_{C_{n,z}}\|_\infty
 \le6\beta_c n^3+12\beta_c n^2.
\tag{GT29}
\]

This is a complete periodic finite-range interaction on one real
coordinate per original site. Its strong norm grows with n. It is
not asserted to be invariant under a one-site translation. Randomly
shifting and mixing these product laws would not automatically give
a finite-range Gibbs representation, and is not done here.

### Specific relative entropy

For a large aligned union of cubes, the relative entropy of the
actual law with respect to GT27 equals the sum of the cube
entropies minus the joint entropy. The stationary Gaussian output
law has entropy density `h_infinity(t)` as proved in SI. Thus

\[
d(P_t\Vert Q_{n,t})
 =\frac{h((P_t)_{C_n})}{n^3}-h_\infty(t)
 \le\frac{6\log2}{n}.
\tag{GT30}
\]

The last bound is the original Markov boundary-information bound:
`h(Y_C)-|C|h_infinity <= I(Y_C;Y_Cc) <= 6n^2 log2`.
It uses the true Gaussian observation marginals and the true
original spin boundary. No independence premise is used for P.

### Specific relative Fisher information at one fixed noise level

Write `s_i^all(t)` for the actual full conditional Lebesgue score
of Y_i given all other observations. It is defined by the
conditional-mean martingale limit and satisfies
`s_i^all=-t^(-1/2)E[Z_i|Y_(Z3)]`.
For the product approximation, the full score at i is the exact
cube marginal score `s_i^(C_n)(t)`. Define

\[
\mathfrak j_n(t)
 =\frac1{n^3}\sum_{i\in C_n}
 E_{P_t}|s_i^{\rm all}(t)-s_i^{C_n}(t)|^2.
\tag{GT31}
\]

This is the relative Fisher defect per fundamental cell, measured
under the actual P_t law. The companion
[two-sided-heat-localization.md](two-sided-heat-localization.md),
TH10--TH11, proves

\[
\int_{t_0}^{t_1}\mathfrak j_n(t)\,dt
 \le\frac{12\log2}{n},
\qquad 0<t_0<t_1<\infty.
\tag{GT32}
\]

Its proof first differentiates the mutual information between a
finite cube and a finite exterior when every observation has the
same varying Gaussian noise. The derivative is minus one half
the sum of the two directional relative Fisher defects. It then
uses the original area information bound and passes the exterior
to infinity by monotonicity of conditional projections. No direct
differentiation of infinite-exterior mutual information is assumed.

One fixed t can be used for an entire geometric sequence. Take
`n_j=2^j` and `0<alpha<1`. Tonelli and GT32 give

\[
\int_{t_0}^{t_1}
 \sum_{j\ge1}n_j^\alpha\mathfrak j_{n_j}(t)\,dt
 \le12\log2\sum_{j\ge1}n_j^{\alpha-1}<\infty.
\tag{GT33}
\]

Consequently, for almost every single fixed `t in [t_0,t_1]`,

\[
\boxed{
d(P_t\Vert Q_{n_j,t})\le6\log2/n_j\longrightarrow0,
\qquad
\sum_j n_j^\alpha\mathfrak j_{n_j}(t)<\infty.
}
\tag{GT34}
\]

Thus the Fisher densities tend to zero with a weighted summability
bound, without changing the observation noise between scales.

## 7. The same approximation has the original source upper envelope

For finite real weights w, the original DSS bound supplies

\[
E_\mu e^{\lambda\sum_xw_x\sigma_x}
 \le\exp\left\{
 \frac{\lambda^2}2\sum_{x,y}|w_xw_y|G(x-y)\right\}.
\tag{GT35}
\]

This follows by bounding the second source derivative using FKG
and DSS, then integrating twice from the zero-field state, as in
FE8--FE9. Apply it separately to each exact cube marginal in
GT27 and multiply. The independent noises add their known
quadratic term. Hence

\[
\begin{split}
E_{Q_{n,t}}e^{\lambda\sum_xw_xY_x}
&\le\exp\left\{\frac{\lambda^2}2
 \left[\sum_z\sum_{x,y\in C_{n,z}}|w_xw_y|G(x-y)
                         +t\sum_xw_x^2\right]\right\}\\
&\le\exp\left\{\frac{\lambda^2}2
 \left[\sum_{x,y}|w_xw_y|G(x-y)+t\sum_xw_x^2\right]\right\}.
\end{split}
\tag{GT36}
\]

The same last envelope holds for P_t. Thus Q does not evade source
control by creating heavy tails; it satisfies a source upper bound
as strong as the available original-model one. For nonnegative w,
the first line uses exactly the Q variance. Signed w are covered
by the displayed absolute-coefficient proxy.

## 8. Macroscopic field collapse despite both weak norms

Let `V(R)=Var_mu M_(C_R)`. The already established original-model
bounds used in GF are

\[
cR^{13/3}\le V(R)\le CR^5.
\tag{GT37}
\]

Their reflected-current/infrared provenance is retained; no new
critical exponent is assumed. For a Schwartz test f, define the
same observed field functional under P_t and Q_(n,t):

\[
F_R(f;Y)=V(R)^{-1/2}\sum_{x\in\mathbb Z^3}Y_xf(x/R).
\tag{GT38}
\]

All sums exist in every finite Lp by the bounds below. For a fixed
nonnegative smooth compactly supported f which is at least one on
`[0,1]^3`,

\[
\operatorname{Var}_{P_t}F_R(f)\ge1.
\tag{GT39}
\]

Indeed, discard all nonnegative spin-covariance contributions except
the two labels in C_R. The independent noise only adds variance.
The tiling estimate FE12 bounds all moments of this field uniformly
at fixed t; in particular its fourth moment is uniformly bounded.

Under Q_(n,t), the independent cubes give a much smaller covariance
proxy. If `1<=n<=R`, let
`a_z=sup_(x in C_(n,z))|f(x/R)|`. Positivity inside each true cube
and the infrared bound yield

\[
\begin{split}
\operatorname{Var}_{Q_{n,t}}F_R(f)
&\le\frac{V(n)}{V(R)}\sum_za_z^2
         +\frac{t}{V(R)}\sum_xf(x/R)^2\\
&\le C_f\left(\frac{n^2}{R^{4/3}}
                         +\frac{t}{R^{4/3}}\right).
\end{split}
\tag{GT40}
\]

For the second line, Schwartz decay gives
`sum_z a_z^2<=C_f(R/n)^3`; use `V(n)<=Cn^5` and the lower
bound for V(R). The same calculation with absolute weights is
the sub-Gaussian proxy in the first line of GT36. Consequently,
for each `p>=1`,

\[
\|F_R(f)\|_{L^p(Q_{n,t})}
 \le C_p\,\mathfrak p(f)
       \left[(n^2+t)R^{-4/3}\right]^{1/2},
\tag{GT41}
\]

where one fixed Schwartz seminorm `mathfrak p` can be chosen,
independent of n,R and t in the fixed compact interval.

Choose the geometric sequence `n_j=2^j`, `R_j=n_j^2`, and one
fixed t for which GT34 holds. Then

\[
\boxed{
F_{R_j}(f)\longrightarrow0\quad\text{in every }L^p(Q_{n_j,t}),
\qquad
\operatorname{Var}_{P_t}F_{R_j}(f)\ge1.
}
\tag{GT42}
\]

The Q convergence holds for every Schwartz f and every fixed list
of mixed moments. The same Hermite-weight argument as FE Section 5,
applied to the seminorm estimate GT41, yields mean-square convergence
of the Q field to zero in a fixed negative Hermite-Sobolev space,
hence convergence in S'. Under P_t the noise variance in this field
is at most `Ct R^3/V(R)->0`. The original variance-normalized
spin fields are tight by FE12 and the Hermite argument, and GT39
with uniform fourth moments makes their subsequential limits
nonzero. Thus the mismatch also occurs at the distribution-field
level, without claiming non-Gaussianity of those true tangents.

### A fixed physical source already separates the laws

Both laws are spin-flip symmetric. For the preceding positive f and
any fixed `h!=0`,

\[
\log E_{P_t}e^{hF_{R_j}(f)}
 \ge\log(1+h^2/2),
\qquad
\log E_{Q_{n_j,t}}e^{hF_{R_j}(f)}\longrightarrow0.
\tag{GT43}
\]

The lower bound uses `E exp(hF)=E cosh(hF)>=1+h^2 Var(F)/2`.
The upper limit follows from the vanishing sub-Gaussian proxy GT40.
Subtracting the identical Gaussian source correction on the two
sides does not change their difference; that correction itself
tends to zero on this field normalization.

In particular the source-weighted metric GT15 cannot tend to zero
on this physical source family: GT17 and GT43 give a strictly
positive limiting lower bound. This detects exactly the missing
information which the two specific densities in GT34 do not see.

## 9. Consequence for the action program

The positive finite-range action GT28 is a controlled counterfamily
to the implication

`small entropy density + small Fisher density + original-type
sub-Gaussian source upper bounds => preserved critical source law`.

It does not refute the usefulness of the local action construction
or its force estimates. It proves that those estimates need a
further physical-source or long-wavelength condition. In particular,
a growing number of sampled sites cannot be omitted when turning
a density norm into a bound on a macroscopic response.

GT15--GT22 give one explicit stronger target. It follows the exact
Gaussian RG source pullback, pays the change in observation noise,
and controls whole naturally sourced output laws and all finite
response derivatives. A proof that the chosen spatial action
approximations are small in this metric uniformly on growing
physical windows, or in another metric with the same field-level
source consequences, remains open. Fixed-window source convergence
alone does not supply that uniformity: GT27 has eventual exact
agreement on every fixed window and still fails GT42--GT43.
Zero-source force control under a physically tilted reference is
useful but is not by itself a proof of this source-law approximation.

The original joint conformal-limit proposition is still unresolved.
These results concern the exact original Ising law and its
approximations, and do not claim a strict refutation of the original
field limit.

## Sources and derivation record

* [gaussian-block-renormalization.md](gaussian-block-renormalization.md),
  GF7--GF20: the actual Gaussian kernel, complete action and source
  scaling. GT11--GT16 retain the physical tilt and its noise shift.
* [collective-channel-curvature.md](collective-channel-curvature.md),
  PC21: exact Gaussian score identities. The source derivative
  formulas GT6--GT9 state their complete physically tilted form.
* [spatial-information-localization.md](spatial-information-localization.md),
  SI9--SI13 and SI17--SI18: entropy density, original boundary
  information and bounded block likelihoods.
* [two-sided-heat-localization.md](two-sided-heat-localization.md),
  TH10--TH11: the integrated actual two-sided Fisher defect. Its
  finite-exterior proof and limiting procedure are retained in
  GT32; the fixed-noise geometric selection is GT33.
* [gaussian-field-equivalence.md](gaussian-field-equivalence.md),
  FE8--FE12 and Section 5: original DSS source control, actual-
  variance tiling, and the common distribution topology. The
  original variance bounds GT37 retain the Duminil-Copin--Panis
  and session-2 BL5--BL11 provenance already recorded in GF.

The density-metric contraction is the explicit Gaussian source
application of the standard Hellinger contraction, whose elementary
proof was included. The block-product construction, simultaneous
weak-norm control and field/source separation are derived above.
No example computation, independent review of unchanged results,
or unproved posterior ferromagnetism is used.
