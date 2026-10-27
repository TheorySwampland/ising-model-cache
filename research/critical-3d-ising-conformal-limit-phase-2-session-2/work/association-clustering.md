# Association, clustering, and the OS vacuum for actual tangents

Date: 2026-10-27. Continuation from main `b3219edd59dd20d99f217498b63801de0d3044fd`. This note supplies the clustering implication left unpaid in that checkpoint. It is an exploration proof, not an independent review of the frozen covariance theorem and not a claim of literature novelty.

## 1. Statement and exact dependency boundary

Let nu be any subsequential law of the original critical free Ising fields with pressure normalization b_a=P^{-1}(a^3). The current [source-growth.md](source-growth.md) and [pressure-tangent.md](pressure-tangent.md) supply stationarity, finite continuous moments of every order, all-moment convergence, and coordinate-time polynomial reflection positivity.

Adopt the actual covariance conclusion PB15 of [pressure-rotation-bridge.md](pressure-rotation-bridge.md), with its explicitly pinned frozen covariance source. It gives

\[
\operatorname{Cov}_\nu(\Phi(f),\Phi(g))
 =c\int f(x)g(x)\,dx
  +\iint f(x)g(y)C_0(y-x)\,dx\,dy,
\tag{AC1}
\]

where c>=0, C_0 is nonnegative and locally integrable, and

\[
C_0(z)\le A_\infty/|z|\qquad(|z|\ge1).
\tag{AC2}
\]

The argument below uses only this off-diagonal decay, not radiality, scale invariance, a pressure exponent, bounded boundary entropy, or nondegeneracy.

**Theorem AC.** Every such actual pressure tangent is strongly mixing under Euclidean translations on its field-generated probability space:

\[
\lim_{|v|\to\infty}\mathbb E_\nu[\overline A\,T_vB]
       =\overline{\mathbb E_\nu A}\,\mathbb E_\nu B,
\qquad A,B\in L^2(\nu).
\tag{AC3}
\]

Consequently all mixed Schwinger moments cluster, the translation action is ergodic, and in each coordinate-time OS Hilbert space

\[
\ker H_i=\mathbb C\Omega.
\tag{AC4}
\]

The zero law is included. A positive spectral gap above the vacuum is not asserted. The conclusion also applies to any other normalization with the same moment convergence, positive-association transfer, and covariance decay; this includes the conditional pure-power family in PE-B once its stated inputs are supplied.

## 2. Positive association passes from the exact lattice model

For nonnegative compact smooth tests f_1,...,f_m, each Phi_a(f_j) is an increasing function of the finitely many spins it uses, since b_a>0. Finite-volume ferromagnetic Ising measures satisfy FKG. This follows from log supermodularity of their nearest-neighbor weights and the FKG theorem; all edge couplings are nonnegative. Free exhaustion therefore gives association for the original infinite-volume free state.

Thus for bounded continuous coordinatewise increasing real functions F,G,

\[
\operatorname{Cov}\bigl(F(\Phi_a(f_1),\ldots,\Phi_a(f_m)),
                        G(\Phi_a(f_1),\ldots,\Phi_a(f_m))\bigr)
 \ge0.
\tag{AC5}
\]

Finite-dimensional convergence passes (AC5) to nu: F, G, and their product are bounded continuous functions. This proves association for every finite collection of nonnegative compact smears. It does not assume a pointwise field exists.

Association extends to continuous increasing functions of these variables that lie in L2. Clip each function monotonically to [-M,M], use (AC5), and let M increase. The L2 convergence of the clips passes all covariances. This extension will be used for linear-growth functions below.

Primary input: Fortuin, Kasteleyn and Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, CMP 22 (1971), 89--103, [doi:10.1007/BF01651330](https://doi.org/10.1007/BF01651330), [original paper PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). All transfer and covariance estimates needed here are written out.

## 3. A covariance bound for functions of two associated blocks

Let (X_1,...,X_m,Y_1,...,Y_n) be an associated real vector with finite second moments. Let F:R^m->R and G:R^n->R be C1 with bounded partial derivatives. Put

\[
\alpha_i=\|\partial_iF\|_\infty,
\qquad\beta_j=\|\partial_jG\|_\infty,
\qquad U=\sum_i\alpha_iX_i,
\qquad V=\sum_j\beta_jY_j.
\]

The four functions U+F, U-F, V+G, V-G are increasing in their respective coordinates and have at most linear growth. Association applies to them by the L2 clipping argument. Adding the inequalities for (U+F,V-G) and (U-F,V+G) gives

\[
2\operatorname{Cov}(U,V)-2\operatorname{Cov}(F(X),G(Y))\ge0.
\]

Adding the inequalities for the two equal-sign pairs gives the other sign. Hence

\[
\boxed{
|\operatorname{Cov}(F(X),G(Y))|
 \le\sum_{i,j}\alpha_i\beta_j\operatorname{Cov}(X_i,Y_j).
}
\tag{AC6}
\]

Every covariance on the right is nonnegative. This proof accommodates unbounded F,G of bounded gradient; their second moments are finite. For complex functions use real and imaginary parts. Taking alpha_i to bound both real and imaginary derivatives, and likewise beta_j, gives the same right side with a harmless factor four. Complex conjugation of F does not change the derivative bounds.

The inequality controls nonlinear bounded cylinder observables through cross-block two-point covariances. It is stronger than an assertion that only the field's linear sector clusters.

## 4. Quantitative clustering on a dense class

Use X_i=Phi(f_i) and Y_j=Phi(tau_v g_j), where all f_i,g_j are nonnegative and compactly supported, and tau_v g(x)=g(x-v). For fixed tests and sufficiently large |v|, their supports are disjoint and all cross distances are at least |v|/2>=1. The contact term in (AC1) is then zero. Equations (AC1)--(AC2) give

\[
0\le\operatorname{Cov}(X_i,Y_j)
 \le\frac{2A_\infty}{|v|}\|f_i\|_1\|g_j\|_1.
\tag{AC7}
\]

Thus for bounded C1 cylinder functions with bounded partial derivatives,

\[
\boxed{
|\operatorname{Cov}(F(X),G(Y))|
 \le\frac{2A_\infty}{|v|}
  \left(\sum_i\alpha_i\|f_i\|_1\right)
  \left(\sum_j\beta_j\|g_j\|_1\right),
}
\tag{AC8}
\]

for real F,G; multiply the right side by four for complex F,G. Constants depend on the fixed cylinders but not on the direction of v. No quantitative rate is asserted here for arbitrary L2 observables.

Signed compact tests cause no difficulty. Given real f in C_c^infinity, choose nonnegative chi in C_c^infinity equal to one on supp f and K>=||f||_infinity. Then

\[
f=f_+-f_-,\qquad f_\pm=(K\chi\pm f)/2\ge0.
\tag{AC9}
\]

Every bounded smooth cylinder of signed compact evaluations is consequently a bounded smooth cylinder of a larger collection of nonnegative evaluations. General Schwartz tests are limits of compact tests in Schwartz topology; continuity of the field and its second moments extends the generated sigma-algebra and the L2 approximation accordingly.

## 5. From cylinder clustering to mixing of the full law

The completed field sigma-algebra is generated by a countable determining family of Schwartz evaluations. Compact smooth tests suffice, and (AC9) permits nonnegative generators. Conditional expectations onto successive finite families of these evaluations approximate any L2 observable in L2.

For a finite-dimensional distribution on R^m, smooth compactly supported functions are dense in L2 of that distribution, by regularity of a finite Borel measure. Such functions are bounded and have bounded derivatives. Thus the cylinders controlled in (AC8) are dense in the entire field-generated L2(nu).

Let A_k,B_k be such approximations to arbitrary A,B in L2(nu). Stationarity makes T_v unitary on ordinary L2(nu), so Cauchy--Schwarz gives, uniformly in v,

\[
\begin{aligned}
|\mathbb E[\overline A T_vB]
 -\mathbb E[\overline {A_k}T_vB_k]|
&\le\|A-A_k\|_2\|B\|_2
 +\|A_k\|_2\|B-B_k\|_2.
\end{aligned}
\tag{AC10}
\]

The products of means have the same type of approximation bound. First take |v|->infinity for fixed k using (AC8), then take k->infinity. This proves (AC3).

For an invariant event E, take A=B=1_E. Equation (AC3) gives nu(E)=nu(E)^2, proving ergodicity. This is ergodicity of each individual tangent. It does not prove that different mesh subsequences have the same tangent law.

## 6. All-moment OS clustering

For arbitrary fixed real Schwartz tests f_1,...,f_m,g_1,...,g_n, set

\[
A=\prod_{i=1}^m\Phi(f_i),\qquad
B=\prod_{j=1}^n\Phi(g_j).
\]

All mixed moments are finite, so A,B are in L2. Applying (AC3) gives exactly

\[
\begin{aligned}
&S_{m+n}(f_1,\ldots,f_m,\tau_vg_1,\ldots,\tau_vg_n)\\
&\hspace{1cm}\longrightarrow
 S_m(f_1,\ldots,f_m)\,S_n(g_1,\ldots,g_n)
 \qquad(|v|\to\infty).
\end{aligned}
\tag{AC11}
\]

No boundedness assumption on the polynomial observables and no uniform pointwise density limit is used in this step. The law's moment controls pay L2 approximation, and the two-point tail pays the dense bounded-cylinder estimate.

The source estimate also provides an explicit moment regularity bound. For a fixed N>3 and q_N(f)=sup_x(1+|x|)^N|f(x)|, SG20 implies

\[
\|\Phi(f)\|_{L^n}\le C_N\sqrt n\,q_N(f)
\qquad(n\ge1).
\]

Hölder and n!>=(n/e)^n then give

\[
|S_n(f_1,\ldots,f_n)|
 \le(C_N\sqrt e)^n\sqrt{n!}\prod_iq_N(f_i).
\tag{AC12}
\]

This is an explicit Gaussian-order smeared moment-growth bound, independent of whether the law is Gaussian. It supplements the tempered continuity already established in pressure-tangent.

Together with the adopted rotation result, coordinate reflection positivity extends to every affine hyperplane by conjugating with a rotation and a translation. These consequences concern the actual pressure tangent; no identification of its normalizer with the original fixed pure power is made.

## 7. Unique OS vacuum and a dense-class low-energy bound

Fix a coordinate time i. Write [A] for the class of a strict-positive-time polynomial and Omega=[1]. On the complete OS Hilbert space,

\[
\langle[A],e^{-tH_i}[B]\rangle_{\rm OS}
 =\mathbb E[(\Theta_i A)\,T_{te_i}B].
\tag{AC13}
\]

All terms lie in ordinary L2. Equation (AC3), stationarity and reflection invariance imply that (AC13) tends to

\[
\overline{\mathbb E A}\,\mathbb E B
 =\langle[A],\Omega\rangle\langle\Omega,[B]\rangle.
\tag{AC14}
\]

The spectral theorem for H_i>=0 gives the strong limit e^{-tH_i}->1_{\{0\}}(H_i). Polynomial classes are dense, so (AC14) identifies this projection with |Omega><Omega| and proves (AC4). The vacuum has norm one.

There is also a quantitative conclusion on a dense cylinder class. If A is a bounded C1 positive-time cylinder of nonnegative compact smears with bounded derivatives and a=[A]-(E A)Omega, then (AC8), applied to the reflected and translated cylinders, gives

\[
0\le\langle a,e^{-tH_i}a\rangle\le C_A/t
\quad\text{for sufficiently large }t.
\tag{AC15}
\]

Such observables have OS classes because polynomial RP extends to the half-space ordinary L2 closure, as proved in pressure-tangent. For small epsilon>0, take t=epsilon^{-1}; on [0,epsilon], exp(-tE)>=e^{-1}. Thus

\[
\|1_{(0,\epsilon]}(H_i)a\|^2
 \le e C_A\epsilon.
\tag{AC16}
\]

This is an upper bound on the low-energy spectral mass of these vectors. It does not prove that positive spectral weight occurs arbitrarily close to zero, and does not prove or exclude a positive gap. Unique vacuum and a spectral gap are separate statements.

A further distinction matters if the tangent has only a Gaussian contact covariance. A nonzero white-noise Euclidean law can have a one-dimensional strict-time OS Hilbert space. Thus nonzero Euclidean variance alone does not guarantee a nontrivial reconstructed propagating field. The subquadratic-source contact-removal criterion in [pressure-covariance.md](pressure-covariance.md) addresses this issue under its explicit additional hypotheses; [pressure-record-selection.md](pressure-record-selection.md) also removes contacts along its possibly zero selected pressure tangent.

## 8. Updated scope of the research package

With the already named frozen covariance and hierarchy inputs adopted, the pressure-tangent family now has full-law mixing, all-order OS clustering, and a unique OS vacuum in addition to the properties proved in the previous batch. No new boundary entropy or critical-exponent premise is required for these conclusions.

For the original conjunction, the remaining difficulties include nondegeneracy at a fixed pure-power normalization, full-sequence uniqueness, the exact normalized two-point power, non-Gaussianity without unproved scalar inputs, and special conformal covariance. Proving clustering for each tangent does not solve those tasks. This note introduces no independent review vote for the adopted frozen claims.
