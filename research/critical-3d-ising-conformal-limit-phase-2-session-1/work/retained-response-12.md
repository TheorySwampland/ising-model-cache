# The actual Gaussian-overlap response on weak sparse cores

Date: 2026-10-28 (America/Los_Angeles). Thirteenth exploration batch, continuing published main `0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f`. The complete `ENTRY.md` was reread. These are author derivations without an independent review. Only this new manuscript is changed by this route.

## 1. Outcome and its necessary limitation

The finite-strength even-response estimate can now be proved for a growing class of **actual cubic-lattice observation windows**, with an arbitrary nonnegative source on the entire original model. The observation is the original two-replica Gaussian overlap experiment. Its output density and posterior denominator are retained exactly.

Let `I` be a finite observed spin set in a zero-field ferromagnetic pair Ising model, or in its prescribed infinite critical free limit. For `S` contained in `I`, write
\[
\mu_S=E\prod_{i\in S}\sigma_i,
\qquad
\delta_z(I)=\sum_{\varnothing\ne S\subseteq I}z^{|S|}\mu_S^2,
\quad z\ge1.
\tag{WO1}
\]
Only even sets contribute. In particular `delta_1` is the chi-square divergence of the actual spin marginal on `I` from unbiased independent spins. Assume `delta_1<1`.

For two independent original replicas, let `q_i=sigma_i tau_i`, and observe
\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,\qquad 0\le u_i\le1,
\tag{WO2}
\]
with independent standard normal noises. Keep the original positive source and its original normalization:
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
C=EX^2>0,\quad g_i=EX\sigma_i,
\]
\[
m_t=E[X^2/C\mid Y(t)],\qquad
A=C^{-2}\sum_{i\in I}u_i^2g_i^4.
\tag{WO3}
\]
There is no restriction of the source to `I`. The new bounds are
\[
\boxed{
\operatorname{Var}(m_t)
\le\frac{16\delta_1}{1-\delta_1}\,t^2 A,
\qquad 0\le t\le\tfrac12,
}
\tag{WO4}
\]
and
\[
\boxed{
\operatorname{Var}(m_t)
\le\frac{8\delta_2}{1-\delta_1}\,t^2 A,
\qquad 0\le t<\infty.
}
\tag{WO5}
\]
Thus the estimate has the required dependence on the original signal `A`, rather than on a source-independent variance ceiling. Its constant is independent of graph size, source support, and the number of observations, once the displayed marginal quantities are controlled.

For the actual critical cubic state, take
\[
I=V_{m,L}:=(m\mathbb Z)^3\cap[-mL,mL]^3,
\qquad m\ge2,\quad L\ge1.
\tag{WO6}
\]
The companion [symmetry-12.md](symmetry-12.md), WP14--WP22, pays
\[
\delta_1+\delta_2\le C_0\frac{(L+1)^4}{m^2}
\quad\hbox{if}\quad (L+1)^2/m\le c_0,
\tag{WO7}
\]
where `c_0` may be decreased by a fixed factor. Consequently this growing original-lattice window satisfies an all-strength bound of the form `Var(m_t)<=C_1 (L+1)^4 m^{-2} t^2 A`. The source can still be a full Poisson source outside and across that window.

If the original allocation covariance satisfies
\[
\|D_u(G_I\circ G_I)D_u\|_{\rm op}\le1,
\tag{WO8}
\]
the already paid odd-signal lower bound combines with WO4. In particular,
\[
\boxed{
\delta_1\le1/25\quad\Longrightarrow\quad
\frac{-\kappa_4(X)}{2C^2}\ge\frac A6.
}
\tag{WO9}
\]
This is an actual finite-observation lower bound in the prescribed lattice model. No auxiliary source law or replacement posterior is used.

The limitation is quantitative and unavoidable for this particular weak-core mechanism. For any observation set with `G_I=I+B` and `||B||op<=rho`,
\[
\boxed{A\le(1+\rho)\max_{i\in I}(g_i^2/C).}
\tag{WO10}
\]
For the complete Poisson source at scale `R`, the previously paid envelope and infrared bound make the right side `O(R^{-1})` when `rho` stays bounded. Therefore these weak-core observations cannot provide a macroscopic positive signal. The even-response closure is new in this actual cubic class; the collective signal needed for a nonzero continuum defect still requires observations with a growing spin-covariance mode.

## 2. Read input and provenance

The following are adopted statements, with their existing scope.

* Frozen Phase 1 unit 3.3.6, [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), blob `ca43a99572cccb10993d765abb466e1a0a82b6a1`, was read in full for this continuation. GA1--GA5 define the actual source and Gaussian experiment. GA7--GA9 give the physical-deficit comparison under its actual FKG posterior. GA15--GA19 give the unchanged signal `A`, the initial operator condition, and the nonperturbative odd lower bound. The pathwise posterior covariance obstruction in GA21--GA26 remains valid outside the additional weak-marginal condition used here.
* [retained-response-09.md](retained-response-09.md), CC13--CC15, gives the boundary-size-independent two-copy estimate for a bounded even spin function and the original positive source. Its proof was read in the preceding continuation; the unchanged theorem is reused below with a spin monomial. No higher-order Ursell monotonicity is needed.
* The companion [symmetry-12.md](symmetry-12.md) was read in full. WP9 is the ordinary spin-moment Wick upper bound, explicitly distinguished there from the withdrawn CJN higher-Ursell import. WP14 is the new hafnian/two-matching determinant estimate; WP18 is its actual sparse-point geometry; WP22 is the full overlap-density consequence. Section 6 below applies the same determinant bound to `2B` to pay the weighted quantity `delta_2`.
* The complete Poisson envelope is the existing FJ3/CC4/WS36 input from symmetry-07 and retained-response-09--10. The original infrared bound also gives the upper variance used in Section 7. Neither is a new scale-uniform Binder floor.
* The older exact retained-response decomposition in [retained-response-02.md](retained-response-02.md), RB11 and RB26--RB31, distinguishes the original response from a nonlinear predictor response under the same observation law. That distinction is kept: WO4 controls the original `m_t` directly. It is not a claim that an arbitrary nonlinear predictor is itself a positive linear Ising source.

The new proof bypasses the unpaid posterior Hessian square estimate by retaining the complete finite-output density and bounding its reciprocal uniformly in this specified class. The independent-bit output below is only an integration reference for exact density identities.

## 3. The exact overlap and output densities

Let `pi` be unbiased independent spins on `I`. Walsh inversion for the actual one-replica marginal gives its density
\[
\frac{d\mathcal L(\sigma_I)}{d\pi}(s)
=\sum_{S\subseteq I}\mu_S s_S,
\qquad s_S=\prod_{i\in S}s_i.
\tag{WO11}
\]
Replica independence squares each Walsh coefficient. Thus the actual overlap density is exactly
\[
p(q):=\frac{d\mathcal L(q_I)}{d\pi}(q)
=\sum_{S\subseteq I}\mu_S^2q_S,
\qquad
1-\delta_1\le p(q)\le1+\delta_1.
\tag{WO12}
\]
This bound is uniform over every overlap configuration, before observation. It is stronger than a total-variation comparison of the original spin marginal.

Construct a reference experiment by applying the same independent coordinate Gaussian channels to independent fair input bits. Let `P_*` be its product output law. In that reference experiment, the individual posterior means are
\[
r_i(y_i)=\tanh(\sqrt t\,u_i y_i).
\tag{WO13}
\]
Under `P_*`, these variables are independent, symmetric about zero, and have
\[
E_*r_i=0,\qquad
v_i:=E_*r_i^2\le\min\{t u_i^2,1\}.
\tag{WO14}
\]
The first quadratic bound follows, for example, from the elementary binary filtering equation `dr=u_i(1-r^2)dW`: its squared mean derivative is at most `u_i^2`, and `r(0)=0`. This is also the one-vertex instance of the previously used endpoint filtering estimate. No assumption on the actual Ising posterior is involved in WO14.

Passing the exact input density WO12 through the channel gives the actual output density
\[
\boxed{
D(y):=\frac{dP_Y}{dP_*}(y)
=E_*[p(q)\mid y]
=\sum_S\mu_S^2r_S(y),
\qquad 1-\delta_1\le D(y)\le1+\delta_1.
}
\tag{WO15}
\]
Here `r_S=product_{i in S}r_i`. The observation strength may be arbitrarily large. The inequality follows by conditional expectation of the pointwise input bound, not by truncating a Taylor expansion in `t`.

For later clarity, the actual posterior on the observed overlaps has density relative to the reference product posterior
\[
\frac{dP(q_I\in\cdot\mid y)}{dP_*(q_I\in\cdot\mid y)}(q)
=\frac{p(q)}{D(y)}.
\tag{WO16}
\]
Consequently its ratio lies between `(1-delta_1)/(1+delta_1)` and the reciprocal. In this particular class one can therefore also conclude
\[
\operatorname{Cov}(q_I\mid y)
\preceq\frac{1+\delta_1}{1-\delta_1}
          \operatorname{diag}(1-r_i(y_i)^2).
\tag{WO17}
\]
To prove the matrix inequality, evaluate the actual variance around the reference mean and use the density upper bound; the actual mean minimizes that quadratic expectation. This extra posterior comparison is licensed by WO12. It is not inferred from WO8 alone, and so does not contradict the older actual Ising counterexample to that latter inference.

## 4. The exact even-source numerator

For the original source, replica independence gives
\[
E[(X^2/C-1)q_S]
=\frac{\operatorname{Cov}(X^2,\sigma_S)}{C}\,\mu_S.
\tag{WO18}
\]
Odd sets have zero coefficient. Since the channel likelihood divided by its independent-bit output density is `product_i(1+r_iq_i)`, WO18 gives the exact numerator
\[
N(y)=\sum_{\varnothing\ne S\subseteq I} c_Sr_S(y),
\qquad
c_S=\frac{\operatorname{Cov}(X^2,\sigma_S)}C\,\mu_S,
\]
\[
\boxed{m_t(y)-1=\frac{N(y)}{D(y)}.}
\tag{WO19}
\]
The expectation of `m_t` under its actual output law is one. Therefore
\[
\boxed{
\operatorname{Var}(m_t)
=E_*\frac{N(Y)^2}{D(Y)}
\le\frac1{1-\delta_1}\sum_{S\ne\varnothing}c_S^2\prod_{i\in S}v_i.
}
\tag{WO20}
\]
For the equality after expanding `N^2`, distinct Walsh products are orthogonal under the product reference law: a site in their symmetric difference contributes an independent centered `r_i`. This calculation retains the actual denominator before using its paid lower bound.

Apply CC15 to the bounded even function `F=sigma_S`, whose oscillation is two. It gives
\[
|\operatorname{Cov}(X^2,\sigma_S)|
\le\left(\sum_{i\in S}g_i\right)^2.
\tag{WO21}
\]
This is an original-pair-model inequality. It is not a covariance inequality in the overlap posterior. Because `g_i>=0`, Holder's inequality on a set of size `n=|S|` yields
\[
\left(\sum_{i\in S}g_i\right)^4
\le n^3\sum_{i\in S}g_i^4.
\tag{WO22}
\]
Combining WO20--WO22, and exchanging finite sums, proves
\[
\operatorname{Var}(m_t)
\le\frac1{(1-\delta_1)C^2}
\sum_{i\in I}g_i^4v_i
\sum_{\substack{S\ni i\\|S|\ {\rm even}}}
|S|^3\mu_S^2\prod_{j\in S\setminus\{i\}}v_j.
\tag{WO23}
\]
This is the source-sensitive expression used below. In particular the full positive source has not been replaced by its number of support sites or by an unrestricted `L^infty` norm.

## 5. Paying the whole observation-strength axis

For even `n>=2` and `0<=t<=1/2`,
\[
n^3t^{n-2}\le16.
\tag{WO24}
\]
At `t=1/2`, the maximum is at `n=4`; from `n=4` onward the ratio of successive even terms is `((n+2)/n)^3/4<=27/32`. The `n=2` term is eight. Smaller `t` only decreases the expression.

Use `v_i<=t u_i^2` for the distinguished site and `v_j<=t`, since `u_j<=1`, for the remaining sites in WO23. Equation WO24 gives
\[
v_i\prod_{j\in S\setminus\{i\}}v_j\,|S|^3
\le16t^2u_i^2.
\]
The sum of `mu_S^2` over any subcollection is at most `delta_1`. This proves WO4 with the original `A`.

A second elementary bound for even `n>=2` is
\[
n^3\le4\,2^n.
\tag{WO25}
\]
Keep `v_i<=t u_i^2`, use only `v_j<=1` elsewhere, and apply WO25 in WO23. This proves the further all-time estimate
\[
\operatorname{Var}(m_t)
\le\frac{4\delta_2}{1-\delta_1}\,t A
\qquad(t\ge0).
\tag{WO26}
\]
For `t>=1/2`, its right side is at most `8delta_2 t^2 A/(1-delta_1)`. For `t<=1/2`, WO4 is stronger than that bound because `delta_2>=4delta_1`. This proves WO5. The proof in fact retains the sharper small-time WO4 and the linear large-time bound WO26.

The source may be any fixed nonnegative summable source in the prescribed infinite state. It is bounded as a spin observable at that fixed lattice scale. Truncating it in `ell^1` passes WO18--WO23 and the posterior means uniformly, while each finite observed spin moment is unchanged. The constants in WO4--WO5 depend only on the displayed marginal quantities, so the resulting theorem is also uniform over subsequently varying finite observation windows for which those quantities are controlled.

### The physical deficit

Write `r_t=E[XX'/C|Y(t)]`. The adopted Gaussian-allocation identities give, under WO8,
\[
\delta_X:=\frac{-\kappa_4(X)}{2C^2}
\ge E r_t^2-\operatorname{Var}(m_t),
\qquad
E r_t^2\ge\frac{tA}{1+t}.
\tag{WO27}
\]
The first inequality uses the actual posterior FKG allocation comparison from GA9; it is not a statement for arbitrary binary priors. The second is the exact projection onto the Gaussian output from GA19. At `t=1/2`, WO4 and WO27 give
\[
\delta_X\ge
\left(\frac13-\frac{4\delta_1}{1-\delta_1}\right)A.
\tag{WO28}
\]
If `delta_1<=1/25`, the bracket is at least `1/6`, proving WO9. More generally any fixed sufficiently small `delta_1` gives a strictly positive uniform coefficient by choosing a fixed positive observation time in WO4.

This pays the desired integrated even-response estimate directly for the original source in the stated observation class. For an already introduced nonlinear predictor under the same output law, the exact RB decomposition still transfers it with its explicitly retained discarded-response error. The proof above does not need that decomposition and does not assert a new positive-source inequality for the nonlinear predictor itself.

## 6. The growing original cubic observation class

For a finite observed set let
\[
B_{ij}=G(i,j)\quad(i\ne j),\qquad B_{ii}=0,
\qquad \rho=\|B\|_{\rm op}.
\tag{WO29}
\]
The companion determinant argument uses the ordinary Wick upper bound `mu_S<=haf(B_S)`. Multiplying its squared coefficient by `z^{|S|}` is exactly the replacement of `B` by `zB` in the two-matching expansion. Hence for `z rho<1`,
\[
\boxed{
1+\delta_z
\le\det(I-z^2B^2)^{-1/2}
\le\exp\left(\frac{z^2\|B\|_F^2}{2(1-z^2\rho^2)}\right).
}
\tag{WO30}
\]
This is an application of WP14 with rescaled entries. It does not change the underlying Ising law or presume that `zB` is its covariance.

On the actual point set WO6, the original infrared bound gives exactly the WP18 estimates
\[
\rho\le C_{\rm IR}\frac{(L+1)^2}{m},\qquad
\|B\|_F^2\le C_{\rm IR}\frac{(L+1)^4}{m^2}.
\tag{WO31}
\]
Decrease `c_0` so that `2rho<=1/2` and the exponential in WO30 is uniformly bounded for `z=2`. Equations WO30--WO31 then give WO7, including its weighted `delta_2` term. By taking a further fixed reduction of `c_0`, `delta_1<=1/25` holds as well.

The original operator hypothesis WO8 can always be met without changing source normalization. For example, use
\[
u_i=\|G_I\circ G_I\|_{\rm op}^{-1/2}
\quad(i\in I).
\tag{WO32}
\]
The matrix has diagonal one and is positive semidefinite, so this is at most one and gives WO8. A more explicit uniform choice follows from the row bound
\[
\sup_i\sum_{j\ne i}G(i,j)^2
\le C_{\rm IR}(L+1)/m^2,
\]
namely `u_i^2=[1+C_IR(L+1)/m^2]^{-1}` with a sufficiently large fixed constant. Thus the observation strengths may remain bounded away from zero and tend to one in the product-core regime. What becomes small below is the original source signal, not a forced reduction of every observation strength.

These conclusions apply to the actual critical cubic source and its actual observed overlaps. They use neither a tree reduction nor an effective pair representation for the point marginal. They also do not use the PM hidden-mass theorem: here the original unconditioned point-marginal moments, rather than a conditional Ising susceptibility, pay the posterior denominator.

## 7. Why this closure still cannot supply the macroscopic signal

The signal obstruction follows from an exact covariance inequality, not from an informal counting argument. The joint covariance matrix of `X` and the observed original spins is positive semidefinite:
\[
\begin{pmatrix}C&g^T\\g&G_I\end{pmatrix}\succeq0.
\]
Its Schur complement gives
\[
gg^T\preceq C G_I,
\qquad
\sum_{i\in I}g_i^2=\|g\|_2^2
\le C\|G_I\|_{\rm op}\le C(1+\rho).
\tag{WO33}
\]
Here the letter `C` still denotes the actual source variance, not a generic constant. Since `u_i<=1`,
\[
A=\sum_i u_i^2(g_i^2/C)^2
\le\max_i(g_i^2/C)\sum_i g_i^2/C
\le(1+\rho)\max_i(g_i^2/C),
\tag{WO34}
\]
proving WO10. Any diffuse source for which the maximum normalized single-spin correlation tends to zero has vanishing `A` throughout this weak-spin-covariance class.

For the complete Poisson source, this can be made explicit using the already paid bounds. Write
\[
X_R=b\sum_xp((x-c)/R)\sigma_x,
\qquad p(u)=(1+|u|^2)^{-s},\quad2<s<5/2.
\]
Let `S_raw` be the variance before multiplying by `b`, and let `b_0=S_raw^{-1/2}`. The inherited normalized envelope and the original infrared variance upper bound are
\[
\widehat w_i(G\widehat w)_i
\le C_s R^{-3}p((i-c)/R),
\qquad \widehat w_i=b_0p((i-c)/R),
\qquad S_{\rm raw}\le C_sR^5.
\tag{WO35}
\]
Since the Poisson profile is strictly positive, division by it gives
\[
\boxed{
\sup_i\frac{(EX_R\sigma_i)^2}{EX_R^2}
=\sup_i(G\widehat w)_i^2
\le\frac{C_s}{b_0^2R^6}
\le C_sR^{-1}.
}
\tag{WO36}
\]
This estimate is uniform in the real center and in the unchanged positive amplitude `b`. Consequently every weak core with bounded `rho` has
\[
A\le C_s(1+\rho)R^{-1}\longrightarrow0.
\tag{WO37}
\]
In particular the all-strength even-response closure and its positive coefficient in WO9 do not by themselves give a Binder floor. With the previously attributed lower-growth statement `R^(3/4)log(2+R) B_R -> infinity`, the certificate `A` in this class is even `o(B_R)`. That last comparison concerns this lower certificate, not an upper bound on the true Binder defect.

A useful geometric necessity follows from the same argument without assuming a weak core. For any observed set and `0<=u_i<=1`,
\[
A\le\left[\max_i(g_i^2/C)\right]\|G_I\|_{\rm op}.
\tag{WO38}
\]
For a diffuse Poisson source, a fixed positive `A` therefore requires the original observed-spin covariance to have an eigenvalue at least of order `R`. The new proof controls the opposite class, where that covariance stays close to the identity. A future macroscopic overlap estimate must handle a genuine collective spin mode while still retaining the actual normalized posterior.

## 8. Position of the advance

The previous exact Gaussian-overlap calculation left a positive-time, source-weighted posterior Hessian budget unpaid. Special tree source classes had supplied complete examples. The present theorem supplies a different genuine Ising class: arbitrarily complicated original source geometry and growing observation windows in the prescribed cubic model, with a verified small-correlation marginal condition. It pays the whole real observation-strength axis through the exact output density, without imposing a false pair-Ising covariance theorem on the overlap posterior.

Its successful mechanism is also its scope boundary. Squaring the original spin Walsh coefficients turns an `L^2` product comparison into a pointwise overlap-density comparison, which gives a uniform reciprocal denominator. That condition excludes the growing spin-covariance mode needed to make a diffuse source's signal macroscopic. The next unresolved task is therefore an even-response estimate which survives such a collective mode, or another original-model lower bound not charged to this weak-core signal.

The manuscript claims no nonzero macroscopic defect, pure-power tightness, scale-selection theorem, Gaussian Markov identification, or conformal limit. It does not modify the original source or invoke the withdrawn CJN higher-order coupling claim. All new arguments are analytic; only a mechanical check of this new file is requested before inclusion in the natural batch.

