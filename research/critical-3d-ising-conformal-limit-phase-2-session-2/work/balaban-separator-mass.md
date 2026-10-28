# A uniformly massive intersecting separator network

Date: 2026-10-28 (America/Los_Angeles). Forward exploration from cache main
f3af2a10360d98855dff441eec50ba8e9c18fbc2. The root guide and the complete
unit ENTRY.md were read. This note changes the eliminated geometry in the
Bałaban-inspired construction and proves a new uniform conditional estimate.
It is an author derivation, not an independent review or a novelty claim.

## 1. Result and scope

For an integer m>=3 let
\[
 A_m=\{x\in\mathbb Z^3:x_i\in m\mathbb Z
                    \text{ for at least one }i\},\qquad U_m=\mathbb Z^3\setminus A_m.
 \tag{BM1}
\]
The same set was called the retained separator in the earlier ordinary-fiber
construction. Here the **separator is eliminated**, and all the open-cell
interior spins in U_m are retained. This is a different block transformation.

There are explicit constants
\[
 \rho=\frac{2895}{2956}<1,\qquad \chi=105
 \tag{BM2}
\]
such that, on every finite subgraph D of A_m, for arbitrary real site fields
b and every choice 0<=J_e<=beta_c,
\[
 \boxed{
 \begin{aligned}
 0&\le\operatorname{Cov}_{D,J,b}(\sigma_x,\sigma_y)
                       \le G_{D,J,0}(x,y),\\
 \sup_x\sum_yG_{D,J,0}(x,y)&<104<\chi,\\
 \sup_x\sum_{y:d_{A_m}(x,y)\ge r}G_{D,J,0}(x,y)
                         &\le\chi\rho^r,\qquad r\ge1 .
 \end{aligned}}
 \tag{BM3}
\]
Missing edges or vertices only improve the upper bound. The same bound
holds with distance in the potential subgraph on D, because every counted
path is inside that graph. Using the whole separator graph or ambient
lattice distance gives valid weaker tail bounds. No constant depends on m, the finite domain,
the boundary record, or the size and signs of b.

The assertion covers all intersections of the three plane families, including
their degree-six lines and junctions. Applying a maximum-degree-four or
two-layer-film argument separately to the faces would not prove it.

The estimate yields an actual uniformly controlled conditional integration,
an exact joint source class along nested subsets of one such network, and,
through [balaban-interface-locality.md](balaban-interface-locality.md), a
complete retained interaction with an exponentially small long-range part
after blocking. It does **not** show that the strong short-range retained
interaction returns to the same class under arbitrary subsequent blocking.
The retained variable is an entire interior spin configuration, not only
its magnetization. The original conformal-limit proposition remains open.

## 2. Precisely adopted input

Two previous inputs are used.

1. The strict bound 4 tanh(beta_c)<1, with each unoriented bond counted once
   in the Gibbs exponential. It is (FL10) in session 1,
   [interface-boundary-02.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md),
   at the pinned main commit above. That note derives beta_c<=W_3/6 from
   the Fröhlich--Simon--Spencer infrared theorem and supplies the rational
   certificate W_3<1531/1000. Its integral certificate is adopted unchanged,
   rather than replaced by a numerical critical-temperature estimate.
   The original source is Fröhlich--Simon--Spencer,
   *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*,
   Commun. Math. Phys. 50 (1976), 79--95,
   [DOI 10.1007/BF01608557](https://doi.org/10.1007/BF01608557).

2. Ding--Song--Sun,
   *A New Correlation Inequality for Ising Models with External Fields*,
   [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
   Corollary 1.3, equation (1.4). On a finite ferromagnetic pair graph,
   covariance at any signed real field is bounded entrywise by the
   zero-field correlation on that same graph. The finite-graph statement,
   field convention, and corollary were read. This is not a signed
   Loewner comparison.

The previous two-layer result does not contain (BM3): its degree-five
nonbacktracking count fails at the present intersections. The new ingredient
is the six-type geometric bound below. All remaining estimates are derived
here from finite sums and conditional probability.

## 3. Six local edge types

Set k(x)=#{i:x_i in m Z}. Vertices of A_m have k=1,2,3.
Nearest-neighbor edges have ordered types
\[
 {\cal T}=(11,12,21,22,23,32).
 \tag{BM4}
\]
At a vertex of type b, moving in a plane coordinate reduces k by one.
There are 2b such directions; they remain in A_m only if b>=2.
For each of the other 3-b coordinates, at most one of its two neighbors
can be on a plane, since m>=3. Let j be the number of these neighbors.
Then 0<=j<=3-b and the remaining outgoing counts are
\[
 n_{b,b-1}=2b\quad(b\ge2),\qquad
 n_{b,b}=2(3-b)-j,\qquad n_{b,b+1}=j .
 \tag{BM5}
\]
The last two terms are omitted when b=3.

For an incoming edge of type ab, its reverse subtracts one continuation
of type ba. Thus the full weighted nonbacktracking continuation sum is
\[
 2b\,v_{b,b-1}
 +(2(3-b)-j)v_{b,b}
 +jv_{b,b+1}-v_{b,a},
 \tag{BM6}
\]
with the same omission conventions. A missing or zero-count incoming
type is not considered. For a deleted subgraph its continuation sum is
no larger.

Choose the positive integer weights
\[
 (v_{11},v_{12},v_{21},v_{22},v_{23},v_{32})
 =(461,661,411,611,739,579).
 \tag{BM7}
\]
Since v_12>=v_11 and v_23>=v_22, (BM6) is largest at j=3-b.
This produces the six-by-six matrix
\[
 T=
 \begin{pmatrix}
 1&2&0&0&0&0\\
 0&0&3&1&1&0\\
 2&1&0&0&0&0\\
 0&0&4&0&1&0\\
 0&0&0&0&0&5\\
 0&0&4&1&0&0
 \end{pmatrix}.
 \tag{BM8}
\]
For m=3 these are exactly the local continuation counts. For every
m>=3 they are an upper comparison in the positive weighted sense just
explained; no comparison of finite-volume eigenvectors is being assumed.

Direct integer multiplication gives
\[
 Tv=(1783,2583,1583,2383,2895,2255)^T=4v-61{\bf1}.
 \tag{BM9}
\]
Consequently the nonbacktracking operator B of any allowed graph obeys
\[
 Bv\le\lambda v,\qquad
 \lambda=\max_\tau\frac{(Tv)_\tau}{v_\tau}
         =\frac{2895}{739}<4 .
 \tag{BM10}
\]
Here v on an oriented lattice edge means its type weight. This is a
pointwise positive supersolution, so it applies to arbitrary finite
subgraphs and to the infinite graph.

The largest possible sum of weights of first outgoing edges is
\[
 \max\{2v_{11}+2v_{12},\,
        4v_{21}+v_{22}+v_{23},\,6v_{32}\}
 =3474,
 \qquad \min_\tau v_\tau=411.
 \tag{BM11}
\]
If N_n(x) denotes the number of nonbacktracking walks of n>=1 edges
from x, induction using (BM10) therefore gives
\[
 N_n(x)\le \frac{3474}{411}\lambda^{n-1}.
 \tag{BM12}
\]
Every simple path is nonbacktracking; repeated-vertex walks only enlarge
this upper count.

The proof also permits coordinate-plane locations P_i subset Z for
which distinct planes in the same family have distance at least three.
Define k(x)=#{i:x_i in P_i}. Equation (BM5), and hence every bound above,
is unchanged. Equal spacing is needed only for the later block notation.

## 4. From the path certificate to conditional mass

For a finite zero-field ferromagnetic Ising graph and x!=y, the
high-temperature expansion gives
\[
 G_{D,J,0}(x,y)
 \le\sum_{\gamma:x\to y\ {\rm simple}}
                   \prod_{e\in\gamma}\tanh J_e .
 \tag{BM13}
\]
Indeed an odd subgraph with boundary {x,y} contains a simple x-to-y
path. Removing such a path leaves an even subgraph avoiding its
edges. Summing all simple paths overcounts the numerator, while the
sum of the remaining even weights is at most the full even partition
sum, which cancels the denominator. This proves the inequality for
inhomogeneous nonnegative couplings without a homogeneity premise.

Write t=tanh(beta_c)<1/4. For r>=1, combine (BM12)--(BM13):
\[
 \begin{aligned}
 \sum_{y:d_{A_m}(x,y)\ge r}G_{D,J,0}(x,y)
 &\le\frac{3474}{411}\sum_{n\ge r}\lambda^{n-1}t^n\\
 &\le
 \frac{3474}{411\lambda}\frac{\rho^r}{1-\rho}
 =\frac{4368968}{41785}\rho^r
 <105\rho^r .
 \end{aligned}
 \tag{BM14}
\]
The diagonal is one. Summing all nonempty paths separately gives
\[
 \sum_yG_{D,J,0}(x,y)
 \le1+\frac{3474}{4\cdot411}\frac1{1-\rho}
 =\frac{864119}{8357}<104.
 \tag{BM15}
\]
The constants use only t<=1/4, so the previously paid strict gap
in t is more than is needed after (BM10).

Apply DSS at the actual field b and ordinary FKG for covariance
nonnegativity. This proves all of (BM3). The certificate
[separator-mass-certificate.py](separator-mass-certificate.py)
checks (BM9)--(BM11), every allowed local count in (BM5)--(BM6),
and the rational inequalities in (BM14)--(BM15), using only Python
integer and rational arithmetic. The geometry and the correlation
theorem remain written mathematical arguments.

### Boundary influence and the infinite conditional kernel

The covariance estimate also controls arbitrary boundary records.
Let a finite patch agree with a larger graph through distance r of
a fixed vertex x. Altering the spins outside the patch changes an
inner-boundary site field by at most 12 beta_c: there are at most
six omitted neighbors, and each spin change is at most two.
Interpolate these site fields on the fixed patch. The derivative
of a spin mean is its covariance with the changed site. Thus,
with an inessential shift of one in r,
\[
 |\langle\sigma_x\rangle_b^\eta
       -\langle\sigma_x\rangle_b^{\eta'}|
 \le12\beta_c\chi\rho^{r-1}.
 \tag{BM16}
\]
This bound holds uniformly in all other real fields.

For a finite observed set, monotone couplings between plus and minus
boundary laws turn the sum of these one-site differences into a
total-variation bound. Hence the finite-patch laws are uniformly
Cauchy on every fixed observed set. They define a unique infinite
Gibbs kernel for every fixed exterior record and arbitrary fixed
real background fields. Its finite-support covariances and centered
source estimates inherit (BM3).

For the prescribed critical free state, the DLR property identifies
its conditional law on A_m given all U_m spins with this kernel
almost surely. Uniqueness supplies a well-defined local-continuity
version for every exterior record. No assertion about the hidden
infinite dimer posterior from the older route is needed.

## 5. Uniform source integration and exact nested composition

Let A be any finite subset of A_m and condition on all spins outside A.
The conditional Hamiltonian is the original ferromagnetic pair graph
on A with fields
\[
 b_x=u_x+\sum_{\substack{y\notin A\\y\sim x}}J_{xy}\eta_y,
 \tag{BM17}
\]
where u is any real background. For a real source w supported in A,
put Y_w=sum_(x in A) w_x sigma_x. By (BM3), symmetry, and
2|w_xw_y|<=w_x^2+w_y^2,
\[
 \operatorname{Var}_{b}Y_w\le\chi\|w\|_2^2.
 \tag{BM18}
\]
The bound holds after adding any real multiple of w to b. Twice
integrating the logarithmic partition derivative gives
\[
 \boxed{
 \log E_b e^{s(Y_w-E_bY_w)}
       \le\frac{\chi s^2}{2}\|w\|_2^2,\qquad s\in\mathbb R .
 }
 \tag{BM19}
\]
The bound uses absolute coefficients before the row sum and does
not invoke a signed covariance comparison.

For two interior source backgrounds u,v, the two entropy Bregman
formulas give
\[
 D(K_u(\eta)\Vert K_v(\eta))
 +D(K_v(\eta)\Vert K_u(\eta))
 \le\chi\|(u-v)|_A\|_2^2 .
 \tag{BM20}
\]
Every exterior record has the same bound. An arbitrary common
probability weight on that record may therefore be averaged without
an additional density or entropy assumption.

Now take any nested family
\[
 \varnothing=A_0\subset A_1\subset\cdots\subset A_J\subset A_m,
 \qquad {\cal R}_j=\sigma(\sigma_x:x\notin A_j).
 \tag{BM21}
\]
Let F be any nonnegative, integrable, nonzero R_J-measurable weight,
let mu^F=F mu/mu(F), and let mu_w^F be its tilt by a finitely supported
linear spin source Y_w. Denote conditional zero-source resampling on
A_j by H_j. Since F is constant on every such fiber, H_j has the
same kernel under mu and mu^F. Their nesting is the ordinary tower
property, with no scale approximation.

Write nu_j=mu_w^F H_j. Their densities relative to mu^F are the
corresponding nested conditional expectations. Conditional entropy
and (BM20) give
\[
 \boxed{
 \begin{aligned}
 \sum_{j=1}^J D(\nu_{j-1}\Vert\nu_j)
 &=D(\mu_w^F\Vert\nu_J)
 \le\chi\|w|_{A_J}\|_2^2,\\
 D(\mu_w^F\Vert\nu_J)+D(\nu_J\Vert\mu_w^F)
 &\le\chi\|w|_{A_J}\|_2^2 .
 \end{aligned}}
 \tag{BM22}
\]
Each one-sided bound can be sharpened by the usual factor one-half;
the displayed common constant is sufficient. In particular there is
no number-of-levels penalty, and the ordinary cube-fiber factor m^2
is absent.

The exact finite-degree multivariate source semigroup of
[balaban-source-composition.md](balaban-source-composition.md)
applies to this filtration as well. It does not require a product
fiber. The variance radius here is controlled by (BM18); its exact
coefficient composition follows from the actual kernels in (BM21).

This is a preserved class of *conditional integrations inside one
fixed massive latent network*. If a later elimination adds a new
set outside that network, (BM10) must be checked for the enlarged
union. Integrating a nonlinear effective Hamiltonian and then
declaring DSS to hold for it would not be justified by (BM22).

## 6. A concrete field replacement

For 3<=m<=a^(-1), a fixed Schwartz function f satisfies the sampled
plane estimate
\[
 \sum_{x\in A_m}|f(ax)|^2\le C_f\,\frac{a^{-3}}m .
 \tag{BM23}
\]
For one coordinate-plane family, sum first in its two tangential
coordinates and then in the normal coordinate with spacing am;
Schwartz decay gives C_f a^(-2)(am)^(-1). Sum the three families,
overcounting their intersections. The same argument handles
absolute tails and hence the infinite sums.

Let X_(a,b)(f)=b sum_x f(ax)sigma_x and define its exact U_m
predictor T_(a,m)(f)=E[X_(a,b)(f)|U_m]. Equations (BM19) and (BM23)
imply, for each fixed p>=1,
\[
 \|X_{a,b}(f)-T_{a,m}(f)\|_{L^p}
 \le C_{p,f}\,b\,a^{-3/2}m^{-1/2}.
 \tag{BM24}
\]
This is valid under every common U_m-record reweighting for which
the law is defined, because the conditional estimate is uniform.

At pressure normalization b=P^(-1)(a^3), the already adopted
P(h)>=c h^(4/3) gives b<=C a^(9/4), so (BM24) is
O_(p,f)(a^(3/4)m^(-1/2)). At a candidate original normalization
b=c a^(3-Delta), it is
O_(p,f)(a^(3/2-Delta)m^(-1/2)); no field tightness assumption is
needed for this difference estimate.

The conditional mean of an eliminated spin can be approximated by
a predictor using a separator ball of radius r and its adjacent
retained spins, with error C rho^r by (BM16). Summing the resulting
absolute errors gives a local version of T_(a,m) at cost
\[
 C_f\,b\,a^{-3}m^{-1}\rho^r .
 \tag{BM25}
\]
A radius proportional to log(1/a), with sufficiently large fixed
constant, makes this error vanish at either stated normalization.
The local predictor is generally nonlinear in the retained spins.

These estimates show that this integration preserves the continuum
field information. They do not by themselves reduce an entire
cell configuration to one scalar block spin.

## 7. What becomes a quantitative Bałaban-style density statement

Group retained spins into cells
I_z=mz+{1,...,m-1}^3. Conditional elimination of A_m is exact and
produces
\[
 H_{\rm ret}(\eta)=H_{U_m}(\eta)+\log Z_{A_m}(b(\eta)),
 \tag{BM26}
\]
first in finite volume; in infinite volume the expression denotes
the compatible interaction specification, not an infinite
partition function.

The general coupling-interpolation and telescoping construction in
[balaban-interface-locality.md](balaban-interface-locality.md)
applies with (BM3). It retains every generated many-spin function.
In particular its coarse-block conclusion writes
\[
 H_{\rm ret}=H_{\rm core}+W_m,
 \qquad
 \sup_z\sum_{X\ni z}e^{a_0\operatorname{diam}_\infty X}
             \|\Psi^{W_m}_X\|_\infty
       \le C m^3e^{-c_0m},
 \tag{BM27}
\]
with fixed positive constants independent of m and the record.
The finite-range core is supported on sets of at most eight
neighboring block variables. It is allowed to be strong.

The support fact is elementary: an interaction constructed from a
separator ball of radius r and its nearest retained neighbors lies
in a coordinate box of side at most 2r+2. When r is below a fixed
fraction of m, it meets at most two adjacent cells per coordinate.
The omitted radii have exponentially small amplitudes. Counting
their possible anchors by C(m+r)^3 and summing their exponential
tail proves (BM27), with a reduced positive decay constant.

The norm is a sum of suprema of complete local functions with an
exponential *diameter* weight. It is not a bound on the sum of all
absolute Walsh coefficients and is not an exponential polymer-volume
norm. Nor is it a Dobrushin smallness statement for H_core.

The resulting next target is precise: control the RG evolution of
this strong finite-range block core, while preserving the small
long-range remainder in (BM27), and obtain a reusable small set of
coarse coordinates. The spectral compression and source-composition
notes offer quantitative pieces of that task. A critical fixed
point, a pure-power field normalization, full-mesh uniqueness,
non-Gaussianity, and special conformal covariance still require
additional arguments.

