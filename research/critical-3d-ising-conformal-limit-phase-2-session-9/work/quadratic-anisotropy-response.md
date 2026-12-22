# A scalar second-response contact outside every nearest-neighbor tangent

Date: 2026-10-28 (America/Los_Angeles). Session 9 working derivation.

**Seventh-batch continuation.** [Stress contact projection](stress-contact-projection.md)
applies conditional-chaos analysis to the different, actual symmetric
tensor array and its specified translation residual. It gives a general
tensor non-tightness bound, an explicit trace-contact projection, and a
quintic residual contact with vanishing magnetic response. The scalar
Hessian calculation below remains the earlier distinct observable.

## Status and relation to inherited work

The statements below are finite-model identities and estimates proved here. They apply to the prescribed critical free Ising state by finite-volume exhaustion, but do not construct a continuum stress tensor. The new point is an explicit scalar contact in the **diagonal Hessian trace** of a nearest-neighbor anisotropy probe, a local score dual to that contact, and an extensive obstruction to removing it with nearest-neighbor coupling Hessians. The obstruction also survives smooth, two-sided ferromagnetic pair extensions through the nearest-neighbor base model.

The exact Gibbs response formula, the conditional smooth-critical-surface curvature formula, the absence of a zeroth-derivative `T2g` channel in a nearest-neighbor metric map, and the one-site translation score are inherited foundations. They are recorded in `navigation/topic/ward.md` under `u335-finite-coupling-hessian`, `u335-critical-surface-curvature`, `u335-axis-metric-rank`, `u335-dlr-translation-score`, and `u337-e-lattice-contact-score`. Their original sources include `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/anisotropic-response.md` and `work/ward-bridge.md`, and the 3.3.7 `work/lattice-ward.md`, at the inherited source commit `ad44e35149b82033b1705c47aabe30227b469c73`. Those statements are not claimed as new here.

No smooth infinite-volume critical manifold, scaling exponent, operator matching, or continuum symmetry is assumed in the propositions below.

## 1. Exact local probe and its scalar Hessian trace

Work first in a finite free subgraph of the cubic lattice, with zero magnetic field and nearest-neighbor coupling `beta`, where `0 < beta < infinity`. Every star used below lies in the graph. Write expectation as `E`. The infinite-volume application takes `beta = beta_c` and the prescribed free-box exhaustion. All sums of probe coefficients and counterterms are finite.

Define symmetrically anchored bond-direction observables

\[
B_i(x)=\frac12\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i}),\qquad i=1,2,3.
\]

Choose the orthonormal traceless diagonal basis

\[
q^1=(1,-1,0)/\sqrt2,\qquad
q^2=(1,1,-2)/\sqrt6,
\quad Q_\alpha(x)=\sum_iq_i^\alpha B_i(x).
\]

A finite-support source `theta_{x,alpha}` enters the actual Hamiltonian exponent by

\[
H_\theta=H_0+\sum_{x,\alpha}\theta_{x,\alpha}Q_\alpha(x).
\tag{1.1}
\]

Thus the edge `{u,u+e_i}` has coupling

\[
\beta_{u,u+e_i}(\theta)=\beta+
\frac12\sum_\alpha q_i^\alpha
(\theta_{u,\alpha}+\theta_{u+e_i,\alpha}).
\tag{1.2}
\]

At zero source this is exactly the original nearest-neighbor model. Every fixed finite-support probe remains ferromagnetic for sufficiently small positive and negative source amplitudes. Equation (1.2) is a definition of a real coupling deformation, not a claim of lattice diffeomorphism symmetry.

The scalar quadratic contact at one star is

\[
P_x:=\sum_{\alpha=1}^2Q_\alpha(x)^2
=\sum_i B_i(x)^2-\frac13\Big(\sum_iB_i(x)\Big)^2.
\tag{1.3}
\]

Using only `sigma_x^2=1`,

\[
\boxed{P_x=1+\frac13\sum_i\sigma_{x+e_i}\sigma_{x-e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
\sigma_{x+s e_i}\sigma_{x+t e_j}.}
\tag{1.4}
\]

In particular, `P_x` is nonnegative, spin-flip even, and a cubic scalar. Its nonconstant terms are pairs at distances `2` and `sqrt(2)`, not nearest-neighbor bonds. The opposite-neighbor coefficient `+1/3` will be decisive.

Now allow any `C^2` nearest-neighbor coupling family with the same first derivatives as (1.1). Let `K_AA` be the second derivative of its Hamiltonian exponent with respect to `theta_A`, where `A=(x,alpha)`. For a fixed observable `F`, finite Gibbs differentiation gives

\[
\partial_A^2 E_\theta F\big|_0
=\kappa(F,Q_A,Q_A)+\operatorname{Cov}(F,K_{AA}).
\tag{1.5}
\]

For real finite-support weights `w_x`, define the diagonal Hessian trace

\[
\mathscr R_w(F)=\sum_{x,\alpha}w_x
\partial_{x,\alpha}^2E_\theta F\big|_0.
\]

Then

\[
\mathscr R_w(F)=\operatorname{Cov}(F,S_w),\qquad
S_w=\sum_xw_xP_x+\widetilde K_w,
\tag{1.6}
\]

where

\[
\widetilde K_w=
\sum_{x,\alpha}w_xK_{(x,\alpha)(x,\alpha)}
-2\sum_{x,\alpha}w_x(EQ_\alpha(x))Q_\alpha(x)
\tag{1.7}
\]

is another finite nearest-neighbor energy combination. Constants in `S_w` are immaterial. The second term in (1.7) retains the finite-box lack of exact local cubic symmetry. In the homogeneous infinite-volume free state it vanishes.

**Scope of the Hessian:** (1.6) is the weighted sum of the diagonal local second derivatives. It is not the second derivative in one globally summed direction `sum_x eta_x Q_alpha(x)`, which also has all `x != y` cross terms. This distinction is essential.

## 2. A local score that detects precisely this scalar contact

For any site `u`, set

\[
m_u=\tanh\Big(\beta\sum_{v\sim u}\sigma_v\Big),\quad
q_u=1-m_u^2,\quad
R_u=\frac{\sigma_u-m_u}{q_u}.
\tag{2.1}
\]

For a spin function `F`, let `partial_u^B F` be its Boolean derivative, half the difference between the values at `sigma_u=+1` and `sigma_u=-1`. If `u,v` are distinct nonneighbors, their conditional law given all other spins is a product. Hence

\[
E[R_uR_vF]=E[\partial_u^B\partial_v^BF].
\tag{2.2}
\]

The denominators are uniformly bounded away from zero:

\[
q_u\ge q_*:=\operatorname{sech}^2(6\beta).
\tag{2.3}
\]

Introduce the cubic-scalar local score

\[
C_x=\frac13\sum_{i=1}^3R_{x-e_i}R_{x+e_i}.
\tag{2.4}
\]

It is a bounded local observable, even under spin reversal. It obeys the exact dual relations

\[
EC_x=0,\qquad E[C_xK]=0
\quad\text{for every finite nearest-neighbor energy combination }K,
\tag{2.5}
\]

and

\[
\boxed{E[C_xP_y]=\frac13\,\mathbf1_{\{x=y\}}.}
\tag{2.6}
\]

To prove (2.5), no nearest-neighbor monomial contains both `x-e_i` and `x+e_i`, so its mixed Boolean derivative is zero. For (2.6), a pair of opposite neighbors has a unique common nearest-neighbor center. In (1.4) its coefficient is `1/3` exactly when that center is `y=x`, and zero otherwise. Taking the three-axis average preserves `1/3`.

Consequently every coupling family in Section 1 has

\[
\boxed{\mathscr R_w(C_x)=w_x/3,}
\tag{2.7}
\]

irrespective of its nearest-neighbor coupling Hessian. This is a fixed local witness of second-order nonclosure of the nearest-neighbor tangent space. It is stronger than merely observing that scalar mixing is allowed by a representation product.

For one local direction `Q_q(x)=sum_i q_i B_i(x)`, with `sum_i q_i=0`, the same calculation gives

\[
\frac{d^2}{dt^2}E_t C_x\big|_{t=0}=|q|^2/6
\tag{2.8}
\]

for every nearest-neighbor path with first derivative `Q_q(x)`. Its first derivative is zero. Formula (2.8) remains true without assuming `EQ_q(x)=0`, because both `EC_x` and `E[C_xQ_q(x)]` vanish.

## 3. Extensive lower bound, uniform over all nearest-neighbor counterterms

**Proposition 3.1.** For every real finite-support `w` and every finite nearest-neighbor energy combination `K`, with arbitrary real coefficients and arbitrary finite support,

\[
\boxed{\operatorname{Var}\Big(\sum_xw_xP_x+K\Big)
\ge \frac{\operatorname{sech}^4(6\beta)}6\sum_xw_x^2.}
\tag{3.1}
\]

**Proof.** Condition first on all even-parity spins. The odd-parity spins are conditionally independent; each has variance at least `q_*`. Every nearest-neighbor energy combination becomes affine in the odd spins. For an odd center `x`, `P_x` depends only on the conditioned even spins and is constant. For an even center it is a quadratic polynomial in the odd spins.

Expand the resulting polynomial in the orthogonal product basis consisting of constants, centered odd spins, and products of two distinct centered odd spins. Distinct pair products are orthogonal even if the pairs share a site: an unshared independent centered factor then has mean zero.

For every even center `x` and every axis `i`, the unordered pair `{x-e_i,x+e_i}` has unique midpoint `x`. Its quadratic coefficient is therefore exactly `w_x/3`; no other `P_y` or nearest-neighbor term can alter it. Retaining just these three pair terms at every even center gives

\[
\operatorname{Var}(\textstyle\sum_xw_xP_x+K\mid\sigma_{\rm even})
\ge \frac{q_*^2}{3}\sum_{x\,\rm even}w_x^2.
\tag{3.2}
\]

Conditional variance is bounded above in expectation by total variance. Interchanging parities gives the same bound on the odd-center sum. Taking the larger of the two sums proves (3.1). No correlation decay or critical input was used. `QED`.

This applies directly to `S_w` in (1.6), since its finite-box mean correction is still nearest-neighbor. It also shows that a scalar thermal calibration, even enlarged to every inhomogeneous nearest-neighbor coupling direction, cannot make the full local scalar Hessian response zero on all observables.

For nonzero `w in C_c^infty(R^3)` and `w_a(x)=w(ax)`, the right-hand side grows as

\[
\frac{q_*^2}{6}\,a^{-3}\int_{\mathbb R^3}|w(z)|^2\,dz\,(1+o(1)).
\tag{3.3}
\]

The lattice sums in (3.3) contain no prefactor. A prefactor `r_a` multiplies the variance lower bound by `r_a^2`.

## 4. Genuine non-tightness, rather than only variance divergence

The same class of observables has a uniform probability obstruction. The following elementary polynomial estimate avoids inferring non-tightness from variance alone.

**Lemma 4.1.** Let `xi_i` be independent centered variance-one variables obtained by standardizing spins whose conditional variance is at least `q_*`. After reducing repeated spin powers, any polynomial `X` of degree at most two has a multilinear representative and satisfies

\[
E X^4\le H_\beta (EX^2)^2,\qquad
H_\beta=6912/q_*^2.
\tag{4.1}
\]

**Proof.** Write `X=c+L+Q`, with `L=sum_i a_i xi_i` and `Q=sum_{i<j}b_{ij}xi_i xi_j`. Then `E xi_i^4 <= 4/q_*`; set `M=4/q_*`. Independence gives `EL^4 <= M(sum_i a_i^2)^2`.

Choose a random partition of the indices into two sets, independently of the spins, and retain the terms of `Q` crossing the partition. Call that bilinear polynomial `Q_cross`. Each edge crosses with probability one half, so `Q=2 E_partition Q_cross` pointwise. Jensen gives

\[
EQ^4\le16 E_{\rm partition}E Q_{\rm cross}^4.
\]

For a fixed partition, condition on one side and apply the preceding linear fourth-moment bound to the other side. Apply Cauchy--Schwarz and the linear bound again to the remaining bilinear coefficients. The result is

\[
E Q_{\rm cross}^4\le M^2\Big(\sum_{i<j}b_{ij}^2\Big)^2.
\]

Finally `|c+L+Q|^4 <= 27(|c|^4+|L|^4+|Q|^4)`, while orthogonality gives `EX^2=c^2+sum a_i^2+sum b_ij^2`. Thus (4.1) follows from `27*16*M^2=6912/q_*^2`. `QED`.

Apply the lemma conditionally on the parity that contains at least half the `w_x^2` mass of centers. The unconditioned-spin polynomial `sum_xw_xP_x+K-c` has degree at most two for every real deterministic centering `c`, and its conditional second moment is at least `q_*^2 ||w||_2^2/6`. Conditional Paley--Zygmund now gives

\[
\boxed{\mathbb P\left\{\left|\sum_xw_xP_x+K-c\right|
\ge\frac{q_*}{\sqrt{12}}\|w\|_{\ell^2}\right\}
\ge\frac{q_*^2}{27648}.}
\tag{4.2}
\]

The numerical constants are deliberately crude. Their uniform positivity is the relevant property. If `||w_a||_2 -> infinity`, there is no tight subsequence after any deterministic centering, even if the nearest-neighbor counterterm coefficients depend arbitrarily on `a`. This includes the unnormalized fixed physical profile of (3.3).

The proof works in each finite box with constants independent of its size. Because all functions involved have finite support for each fixed `a`, the same identities and probability bound pass to the prescribed infinite-volume free state.

## 5. Smooth ferromagnetic pair extensions cannot cancel the contact either

Suppose the probe family is enlarged to arbitrary finitely many pair edges, but remains ferromagnetic in a full neighborhood of zero source and equals the nearest-neighbor model at zero. For every absent edge `e`,

\[
J_e(0)=0,\quad J_e(\theta)\ge0,
\qquad DJ_e(0)=0,\qquad D^2J_e(0)\succeq0.
\tag{5.1}
\]

These are the elementary first- and second-derivative conditions at a local minimum. In particular, for the diagonal Hessian trace with `w_x >= 0`, every absent-edge coefficient `k_uv` of the added pair counterterm is nonnegative. Mean corrections in (1.7) affect only nearest-neighbor edges.

Conditional on one parity, the observable still has degree at most two. Its coefficient on the designated opposite pair is now

\[
w_x/3+k_{x-e_i,x+e_i}\ge w_x/3.
\tag{5.2}
\]

Thus (3.1) and (4.2) remain valid for nonnegative `w`, even with all these pair extensions. Locally, the score witness reads

\[
E[C_x S_w]=\frac{w_x}{3}
+\frac13\sum_i k_{x-e_i,x+e_i}\ge\frac{w_x}{3}.
\tag{5.3}
\]

The restrictions matter. The family is smooth and defined for positive and negative source parameters. The counterterms are pair interactions. Nonnegative weights are needed in this extension. This statement does not cover arbitrary signed non-nearest-neighbor counterterms or general composite source terms.

Indeed, (1.4) gives an explicit escape if signed additional pair probes are allowed: adding `-P_x` up to a constant at second order cancels that scalar contact. It requires negative distance-two opposite-pair Hessian coefficients. Such a family still returns to the original model at zero source but immediately leaves the ferromagnetic pair cone. The result therefore identifies a genuine limitation of a ferromagnetic probe convention, not a prohibition on all probe constructions.

## 6. The local obstruction does not by itself survive against slow spin tests

The score's microscopic nonzero pairing must not be interpreted as a continuum stress obstruction. The same exact conditional identity shows why.

Let `b_a=c a^{3-Delta}` and `Phi_a(f)=b_a sum_z sigma_z f(az)`. For nonadjacent `u,v`,

\[
E[R_uR_v e^{i\Phi_a(f)}]
=-\sin(b_af(au))\sin(b_af(av))
E\exp\Big(i b_a\sum_{z\ne u,v}\sigma_zf(az)\Big).
\tag{6.1}
\]

For a fixed compactly supported weight `w` and a Schwartz `f`, this implies

\[
\left|E\left[\sum_xw(ax)C_x\,e^{i\Phi_a(f)}\right]\right|
\le C_{w,f}\,b_a^2a^{-3}
=C_{w,f}\,a^{3-2\Delta}.
\tag{6.2}
\]

The same rate holds for a fixed finite `C_b^2` cylinder of the slow spin fields: the mixed Boolean derivative is controlled by its bounded Hessian times the two single-spin increments. For the target `1/2 < Delta < 1`, the right-hand side tends to zero. This is a specialization of the inherited conditional-score mechanism, not a new field-limit theorem.

Equations (2.7) and (6.2) are compatible. They test different observable classes. The former detects an exact local contact and proves nonclosure in the full microscopic observable space. The latter shows that this particular dual score becomes invisible to fixed smooth spin cylinders at the relevant normalization.

## 7. Constructive subtraction of the quadratic innovation

There is an explicit local subtraction that removes the conditional quadratic noise responsible for the new lower bound while preserving fixed slow-source responses asymptotically. This gives more than a warning about non-tightness, but does not solve the retained-response estimate.

Fix one bipartition, conditioning on the even spins. Write the quadratic coefficients of `P_w=sum_xw_xP_x`, viewed as a polynomial in the odd spins, as `c_uv=c_vu`, with unordered pairs counted once. They are deterministic. For an opposite pair `{u,v}={x-e_i,x+e_i}` with even center `x`, `c_uv=w_x/3`. For a diagonal pair at distance `sqrt(2)`, the coefficient is `-(w_x+w_y)/6`, where `x,y` are its two common nearest-neighbor centers. All other pair coefficients vanish. In particular,

\[
\sum_{u<v\,\rm odd}|c_{uv}|\le3\sum_{x\,\rm even}|w_x|.
\tag{7.1}
\]

Define, on the original spin probability space,

\[
N_w^{\rm odd}=\sum_{u<v\,\rm odd}c_{uv}
(\sigma_u-m_u)(\sigma_v-m_v),\qquad
R_w^{\rm odd}=P_w-N_w^{\rm odd}.
\tag{7.2}
\]

The conditional means `m_u` are the same local functions in (2.1). Although conditional expectation is a useful description, the expression (7.2) is an explicit finite-range spin observable: each summand uses only its two endpoints and their nearest neighbors.

Conditional on the even spins, `N_w^{odd}` is the degree-two orthogonal product component, and `R_w^{odd}` is affine in the odd spins. Consequently,

\[
EN_w^{\rm odd}=0,\qquad
E[N_w^{\rm odd}(R_w^{\rm odd}+K)]=0
\tag{7.3}
\]

for every nearest-neighbor energy combination `K`, and

\[
\operatorname{Var}(P_w+K)
=\operatorname{Var}(N_w^{\rm odd})
+\operatorname{Var}(R_w^{\rm odd}+K),
\tag{7.4}
\]

\[
\operatorname{Var}(N_w^{\rm odd})
=E\sum_{u<v\,\rm odd}c_{uv}^2q_uq_v
\ge\frac{q_*^2}{3}\sum_{x\,\rm even}w_x^2.
\tag{7.5}
\]

There is also the matching upper bound

\[
\operatorname{Var}(N_w^{\rm odd})\leq\sum_{x\,\rm even}w_x^2.
\tag{7.5a}
\]

Indeed, the axial coefficients contribute exactly one third of the displayed sum. For diagonal pairs, use `(w_x+w_y)^2 <= 2w_x^2+2w_y^2`; each center participates in twelve such pairs, so their total squared coefficient is at most two thirds of the sum. Finally `q_u q_v <= 1`. Thus the large quadratic component is explicitly identified, has the asserted volume-order variance for a smooth nonzero profile, and is orthogonal to every possible nearest-neighbor Hessian counterterm.

For a characteristic test, the two-site conditional identity gives

\[
\left|E[N_w^{\rm odd}e^{i\Phi_a(f)}]\right|
\le b_a^2\sum_{u<v\,\rm odd}|c_{uv}|\,|f(au)f(av)|
\le3b_a^2\|f\|_\infty^2\sum_{x\,\rm even}|w_x|.
\tag{7.6}
\]

The two factors `q_u q_v` appearing before the Boolean derivative are at most one. A fixed `C_b^2` cylinder satisfies the corresponding bound with its Hessian norm and the test-function vector norms.

For `w_x=w(ax)` with a fixed compact profile, (7.6) is `O(a^{3-2Delta})`. Hence replacing `P_w+K` by `R_w^{odd}+K` changes every such fixed slow characteristic response by a quantity tending to zero at the target exponents, despite removing a component of variance of order `a^{-3}`. Choosing the opposite bipartition gives a second valid subtraction; no commutation or joint orthogonality between the two choices is asserted.

The subtraction is not a nearest-neighbor coupling counterterm. It is a local composite source correction. Its proof controls the removed component on a declared test class; it does not supply tightness, a limit, thermal identification, or a bound for the retained component. This is a concrete interface for a projected stress/trace response construction. The conditional-score method is inherited; its identification with the specific scalar Hessian contact and the exact orthogonal decomposition (7.4) are the present specialization.

## 8. Consequence for session 9

The finite probe can be specified and its first two variations computed without granting a stress tensor. Its scalar diagonal second variation produces the explicit contact (1.4). Neither centering, a single thermal calibration, nor an arbitrary nearest-neighbor coupling Hessian can remove that contact on all microscopic observables. Smooth ferromagnetic pair extensions also fail to do so for a positive diagonal Hessian trace. The failure is extensive and gives genuine non-tightness for the unnormalized scalar response action.

This makes a constructive choice precise: a continuum response theory must either admit an enlarged signed/composite source space and prescribed contact counterterms, or work in a quotient/projection controlled only on its declared slow-source test space. Section 7 constructs one such contact subtraction and pays its slow-source error, while leaving its retained scalar response completely explicit. Controlling that retained response, its collision regions, and its mixing with the trace/thermal sector remains the substantive next problem. None of the results proves or refutes the original Ising conformal-limit statement.


## Sources and proof status

The general finite Gibbs formulas and source-map restrictions are inherited from [anisotropic-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/anisotropic-response.md). The distinction between a contact score and a stress divergence is recorded in [ward-bridge.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), and the earlier smooth-cylinder conditional-score mechanism is in [lattice-ward.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lattice-ward.md).

Earlier finite-range pair non-tightness results are indexed by `u335-finite-range-pair-noise`; no claim of discovering microscopic pair noise in general is made. The increment here is its exact identification in the scalar local anisotropy Hessian, the dual witness, the bound uniform over arbitrary nearest-neighbor compensation, the ferromagnetic-pair Hessian restriction, and the response-preserving quadratic subtraction. The arguments above are complete author-level derivations; no independent review or literature-priority claim is made.
