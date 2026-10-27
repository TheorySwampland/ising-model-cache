# Quadratic source error after exact conditional projection

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main 49f1c565df74194b36742e46d1d820b2b6409726. The root AGENTS.md and this unit's complete ENTRY.md were read. All expectations concern the prescribed infinite-volume critical free state, or the explicitly named auxiliary coupling with that one-copy marginal.

## 1. Result and scope

The random geometry in [residual-integrability.md](residual-integrability.md) need not have short-range higher cumulants. Nevertheless, its contribution through the **eliminated smooth-source variables** admits a stronger control than the field replacement estimate alone suggests. The first-order error vanishes after projecting onto the true conditional predictor. This gives a quadratic error for generating functions and every fixed connected source response, and a fourth-order information cost for the induced law of the retained record.

Write X for a finite linear combination of pressure-normalized smeared fields, let Q be a retained sigma-field, and put

\[
M=E[X\mid Q],\qquad R=X-M.
\tag{RG1}
\]

Suppose the residual has a Gaussian exponential bound with scale epsilon:

\[
E e^{sR}\le e^{s^2\epsilon^2/2},
\qquad s\in\mathbb R,\qquad 0\le\epsilon\le1.
\tag{RG2}
\]

The original pressure source bound controls the exponential moments of X and M on every fixed compact source set. Under these actual inputs:

* the annealed generating-function error and every fixed mixed cumulant error are O(epsilon squared);
* the two full tilted spin laws with densities proportional to exp(X) and exp(M) have relative entropy O(epsilon squared), in either direction;
* their retained-record marginals have chi-square divergence and relative entropy O(epsilon to the fourth power), in either direction, and total variation O(epsilon squared).

For the exact dimer record, epsilon squared is O(b_a squared / a), hence O(a to the power 7/2) at b_a=P inverse(a cubed). The retained-marginal entropy error is then O(a to the power 7).

There is also an actual mesoscopic extension. Retain every polynomial spin moment through fixed degree k in each block of physical side ell. A block-Neumann flow gives

\[
\boxed{\quad
\epsilon_a^2\le C_{k,f,\beta_c}\,
 b_a^2 a^{-5}\ell^{\,2k+4}
\le C_{k,f}\,a^{-1/2}\ell^{\,2k+4}
\quad}
\tag{RG3}
\]

at pressure normalization. Consequently **every fixed mesoscopic block size ell comparable to a to the power theta, with 0<theta<1, is accessible using finitely many retained moments per block**: choose k with (2k+4) theta>1/2. At theta=1, one-site blocks retain the complete spin configuration and have zero residual.

These are estimates for original-model observables, actual conditional projections, and actual source tilts. They neither prove rooted disagreement-cluster uniform integrability nor make the retained-record density local. In particular the predictor E[X|Q] can depend on the entire retained record. The complete conformal-limit problem remains open.

## 2. An abstract conditional-projection estimate

Let X=(X_1,...,X_d) be a centered real random vector. Consider a family of such vectors, indexed below by a mesh. Assume that, for every fixed T, the real exponential moments satisfy a uniform bound

\[
\sup_{|u_i|\le T}E e^{u\cdot X}\le C_T<\infty.
\tag{RG4}
\]

For one sigma-field Q set M_i=E[X_i|Q], R_i=X_i-M_i. Conditional Jensen gives the same bound for M. Suppose, for each i,

\[
E e^{sR_i}\le e^{s^2\epsilon^2/2},
\qquad s\in\mathbb R,\quad \epsilon\le1.
\tag{RG5}
\]

Different coordinate scales can be retained; a common maximum is enough for the statements here. No independence of R, M, or the coordinates is assumed.

Gaussian-tail integration and Holder's inequality give, for fixed p,T and d,

\[
E\left[(\textstyle\sum_i|R_i|)^p
               e^{T\sum_i|R_i|}\right]\le C_{p,T,d}\epsilon^p.
\tag{RG6}
\]

For example each R_i/epsilon has uniformly bounded moments and exponential moments by the Chernoff tail from (RG5); Holder handles the finite sum. When epsilon=0 all residuals vanish. The estimate also holds after weighting by exp(u dot M), with |u_i| bounded, by one further Cauchy--Schwarz inequality and (RG4). The normalizing denominator is at least one because E M=0.

### Entire generating functions and the cancellation of the linear error

Define the entire functions

\[
Z_X(z)=E e^{z\cdot X},\qquad
Z_M(z)=E e^{z\cdot M},\qquad z\in\mathbb C^d.
\]

Their analyticity follows by domination on compact complex polydiscs using (RG4); absolute values depend only on the real parts, and differentiated factors are paid by a slightly larger real exponential moment. Since z dot M is Q-measurable and E[R_i|Q]=0,

\[
E[e^{z\cdot M}(z\cdot R)]=0.
\tag{RG7}
\]

The exact identity and elementary entire remainder estimate

\[
\begin{split}
Z_X(z)-Z_M(z)
 &=E\left[e^{z\cdot M}
       \left(e^{z\cdot R}-1-z\cdot R\right)\right],\\
|e^w-1-w|&\le\tfrac12|w|^2e^{|w|}
\end{split}
\]

therefore imply

\[
\boxed{\quad
\sup_{|z_i|\le T}|Z_X(z)-Z_M(z)|
 \le C_{T,d}\epsilon^2 .
\quad}
\tag{RG8}
\]

Indeed Cauchy--Schwarz bounds the first expectation by

\[
\tfrac12
(Ee^{2\operatorname{Re}(z\cdot M)})^{1/2}
\left(E|z\cdot R|^4e^{2|z\cdot R|}\right)^{1/2},
\]

which has the asserted order by (RG4)--(RG6). This uses the conditional predictor, not a raw block average whose residual may have nonzero conditional mean.

There is a fixed polydisc about zero, independent of the mesh, on which both generating functions stay within distance 1/2 of 1. To see this, bound E|z dot X| exp(|z dot X|) by a constant times max_i|z_i| using a slightly larger fixed exponential moment; the same holds for M. Their logarithms, chosen to vanish at zero, are analytic on this polydisc. Equation (RG8) and the derivative bound for log on the disk |w-1|<1/2 give

\[
\sup_{|z_i|\le r_0}
|\log Z_X(z)-\log Z_M(z)|\le C\epsilon^2
\tag{RG9}
\]

after choosing a smaller fixed radius if necessary. Cauchy's formula now proves, for every fixed multi-index alpha,

\[
\boxed{\quad
|\partial^\alpha\log Z_X(0)
   -\partial^\alpha\log Z_M(0)|
 \le C_\alpha\epsilon^2 .
\quad}
\tag{RG10}
\]

Thus every fixed mixed connected response has the same quadratic replacement error. There is also the exact matrix identity

\[
\operatorname{Cov}(X)-\operatorname{Cov}(M)
 =E[RR^{\mathsf T}]\succeq0.
\tag{RG11}
\]

The vanishing first moment and the positive covariance remainder are exact; no general sign is asserted for higher cumulant differences.

## 3. A fourth-order error for the retained marginal under a source tilt

Fix a real bounded source vector u and absorb it into the scalar X, M, R of (RG1). Constants below may depend on this fixed source set. Define probability laws on the original spin space by

\[
\frac{d\mu_X}{d\mu}=\frac{e^X}{Z_X},\qquad
\frac{d\mu_M}{d\mu}=\frac{e^M}{Z_M},
\tag{RG12}
\]

and let nu_X, nu_M be their pushforwards to the retained record. These are ordinary source tilts at a fixed mesh. No modification of the original zero-source model is made.

Because the second tilt is Q-measurable, it preserves the original conditional law given Q. Put

\[
L(Q)=E[e^R\mid Q],\qquad A(Q)=L(Q)-1,\qquad
m=E_{\nu_M}L=\frac{Z_X}{Z_M}.
\tag{RG13}
\]

Conditional Jensen gives L>=1. The conditional centering also yields

\[
0\le A=E[e^R-1-R\mid Q]
\le\tfrac12 E[R^2e^{|R|}\mid Q].
\]

Conditional Jensen, followed by (RG6) with the Q-measurable tilt, gives for every fixed p>=1

\[
\boxed{\quad
\|A\|_{L^p(\nu_M)}\le C_p\epsilon^2,\qquad
1\le m\le1+C\epsilon^2 .
\quad}
\tag{RG14}
\]

The same bound holds for the nonnegative exact conditional source correction

\[
W(Q)=\log E[e^R\mid Q]=\log L(Q),
\qquad 0\le W\le A.
\tag{RG15}
\]

This is an averaged bound under an actual source-tilted retained law. It is not a supremum over retained records.

### Full-spin relative entropies

The reverse relative entropy is exactly the generating-function correction:

\[
\boxed{\quad
D(\mu_M\|\mu_X)=\log(Z_X/Z_M).
\quad}
\tag{RG16}
\]

Indeed E_{\mu_M}R=0. Thus this entropy lies between zero and C epsilon squared. In the other direction,

\[
D(\mu_X\|\mu_M)=E_{\mu_X}R-\log m.
\]

Moreover

\[
E_{\mu_X}R
=\frac{E_{\mu_M}[R(e^R-1)]}{E_{\mu_M}e^R}
\le E_{\mu_M}[R^2e^{|R|}]
\le C\epsilon^2,
\]

where the removed linear term again has expectation zero and the denominator is at least one. Consequently

\[
0\le D(\mu_X\|\mu_M),D(\mu_M\|\mu_X)
\le C\epsilon^2.
\tag{RG17}
\]

### Retained-record relative entropies

The exact induced density is

\[
\frac{d\nu_X}{d\nu_M}=\frac{L}{m}.
\tag{RG18}
\]

Hence

\[
\begin{split}
\chi^2(\nu_X\|\nu_M)
 &=\frac{\operatorname{Var}_{\nu_M}(L)}{m^2},\\
\chi^2(\nu_M\|\nu_X)
 &=E_{\nu_M}\frac{(L-m)^2}{mL}.
\end{split}
\]

Since m,L>=1, (RG14) with p=2 proves

\[
\boxed{\quad
\chi^2(\nu_X\|\nu_M)+\chi^2(\nu_M\|\nu_X)
 \le C\epsilon^4 .
\quad}
\tag{RG19}
\]

Using log x<=x-1 for the entropy bound and Cauchy--Schwarz for total variation gives

\[
\boxed{\quad
D(\nu_X\|\nu_M)+D(\nu_M\|\nu_X)\le C\epsilon^4,
\qquad
\|\nu_X-\nu_M\|_{\rm TV}\le C\epsilon^2 .
\quad}
\tag{RG20}
\]

The gain arises because the retained density itself first changes at second order in the eliminated residual. It is not an assumption of independence or a concentration theorem for the full geometry.

The entropy chain rule makes the interpretation explicit. Under the X tilt the conditional spin law is tilted by exp(R)/L; under the M tilt it is unchanged. The full entropy in (RG17) splits into the retained entropy in (RG20) plus the average conditional entropy. The latter can remain of order epsilon squared while the former is already of order epsilon to the fourth power.

### Leading conditional covariance correction

Taylor's formula, conditional centering, and the same moment estimates show

\[
\left\|L-1-\tfrac12E[R^2\mid Q]\right\|_{L^p(\nu_M)}
\le C_p\epsilon^3.
\]

Since 0<=A-log(1+A)<=A squared/2, this gives

\[
\left\|W-\tfrac12E[R^2\mid Q]\right\|_{L^p(\nu_M)}
\le C_p\epsilon^3.
\tag{RG21}
\]

If the residual law given Q is symmetric, the conditional cubic moment vanishes and the remainder improves to O(epsilon to the fourth power). No symmetry is assumed for a general dimer posterior with its signed fields.

## 4. Direct application to the original infinite dimer posterior

Let x_z^-=(2z_1,z_2,z_3), x_z^+=x_z^-+e_1, with q_z and p_z as in CF1. Take Q to be the sigma-field of the entire infinite q record, and define

\[
X_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
M_a(f)=E[X_a(f)\mid Q].
\tag{RG22}
\]

At each fixed mesh all Schwartz sums are absolutely convergent. In particular the predictor is a well-defined random tempered distribution and is linear in f. The exact dimer split gives

\[
X_a(f)-M_a(f)
=b_a\sum_z
\bigl(f(ax_z^-)-f(ax_z^+)\bigr)
\bigl(p_z-E[p_z\mid Q]\bigr).
\tag{RG23}
\]

The directly infinite-state estimate CF16, which does not require a finite-posterior limit, supplies (RG2) with

\[
\epsilon_a(f)^2=
\frac{b_a^2}{\beta_c}
\sum_z\bigl(f(ax_z^-)-f(ax_z^+)\bigr)^2
\le C_{f,\beta_c}\,b_a^2a^{-1}.
\tag{RG24}
\]

The last bound is the mean-value estimate and a summable Schwartz derivative seminorm. For finitely many tests one may take the largest of these scales, with a harmless constant depending on their number.

At pressure normalization, the already established source bound SG4 with K_a=1 provides (RG4) for every fixed collection of Schwartz tests. The actual lower magnetic bound P(h)>=c h^(4/3), already sourced in RS3, gives b_a<=C a^(9/4). Therefore

\[
\boxed{\quad
\epsilon_a^2=O(a^{7/2}),\quad
Z_X-Z_M=O(a^{7/2}),\quad
\kappa_\alpha(X)-\kappa_\alpha(M)=O(a^{7/2})
\quad}
\tag{RG25}
\]

uniformly on each compact complex source set for the generating functions, and for every fixed cumulant multi-index. Both full-spin tilted relative entropies are O(a^(7/2)); both retained-marginal relative entropies are O(a^7), and retained total variation is O(a^(7/2)).

No root-cluster tail estimate or identification of an infinite-volume replica posterior is used. The true nonlinear predictor is essential: the raw q contribution differs from X by a dipole sum, but that sum's conditional mean need not vanish, as CL8--CL9 explicitly demonstrate.

## 5. What is gained for the replica geometry itself

The auxiliary infinite coupling of RI10--RI11 has the correct original spin marginal. Given its geometric/background record G=(q,D,eta,omega), the remaining cluster colors are independent fair signs. More generally retain also every color on clusters larger than n, as in RI12. Let Q_n be this retained sigma-field and

\[
M_{a,n}(f)=E[X_a(f)\mid Q_n],\qquad
R_{a,n}(f)=\sum_{C:|C|\le n}\varepsilon_C a_C,
\]

\[
a_C=\sum_{z\in C}h_z,\qquad
h_z=b_a(-1)^{z_1}
       \bigl(f(ax_z^-)-f(ax_z^+)\bigr).
\tag{RG26}
\]

Gaussian domination survives this geometry-measurable color deletion by RI17, uniformly in n. Thus all conclusions above apply with the same order epsilon_a squared=O(b_a squared/a), uniformly in the cutoff n. They apply also when no colors are additionally retained.

For real sources the exact conditional correction and variance are

\[
W_n=\sum_{|C|\le n}\log\cosh a_C,\qquad
V_n=\sum_{|C|\le n}a_C^2.
\tag{RG27}
\]

The elementary inequalities

\[
0\le\tfrac12u^2-\log\cosh u\le\tfrac1{12}u^4
\quad(u\in\mathbb R)
\]

follow by integrating tanh u<=u and tanh u>=u-u cubed/3 for u>=0, then using evenness. Consequently

\[
0\le\tfrac12V_n-W_n
\le\tfrac1{12}\sum_Ca_C^4\le\tfrac1{12}V_n^2.
\tag{RG28}
\]

Conditional Jensen, the Gaussian residual bound, and the source-tilted Holder estimate give

\[
\|V_n\|_{L^p(\nu_{M_{a,n}})}\le C_p\epsilon_a^2,
\qquad
\left\|W_n-\tfrac12V_n\right\|_{L^p(\nu_{M_{a,n}})}
\le C_p\epsilon_a^4.
\tag{RG29}
\]

Thus the annealed correction has the controlled leading term

\[
\log\frac{E e^{X_a(f)}}{E e^{M_{a,n}(f)}}
=\tfrac12E_{\nu_{M_{a,n}}}V_n+O(\epsilon_a^4).
\tag{RG30}
\]

One way to prove the final remainder directly is to expand exp(R) through third order under its conditional symmetric law; its fourth-order exponential remainder has expectation O(epsilon_a to the fourth power). Taking the scalar logarithm adds another term of that same order.

At zero background source the problematic fourth-cumulant decomposition RI27 is still exact:

\[
\kappa_4(R_{a,n})=
-2E\sum_Ca_C^4+3\operatorname{Var}(V_n).
\]

Both terms now have the actual bound O(epsilon_a to the fourth power)=O(a^7) at pressure normalization. This is a **smooth-source estimate**, not a spatial summability bound for the geometry cumulant kernel. It does not rule out distant correlations of V_n at fixed lattice sources, and does not establish CP14. It shows that those correlations cannot leave an order-one contribution through these eliminated macroscopic source directions.

### A uniform conditional action after retaining the exceptional colors

There is a separate estimate which is weaker in its power of a but uniform over the entire retained record. Cauchy--Schwarz within each cluster gives, deterministically,

\[
V_n=\sum_{|C|\le n}\left(\sum_{z\in C}h_z\right)^2
\le n\sum_z h_z^2.
\]

Thus for every real smooth source and every retained geometry,

\[
\boxed{\quad
0\le W_n(h)\le\tfrac n2\|h\|_2^2.
\quad}
\tag{RG40}
\]

No property of the retained-record distribution enters this estimate. If an arbitrary further Q_n-measurable background weight exp(B) is inserted, with finite positive normalizing integral, the relative logarithmic partition-function correction from integrating these colors is still between zero and n||h||_2 squared/2. Indeed it is log of a weighted average of exp(W_n). The corresponding retained density ratio is pointwise between exp(-n||h||_2 squared/2) and exp(n||h||_2 squared/2). This assertion requires no boundedness, mixing, or Gaussian control for B.

For complex sources the same conclusion about smallness, without the positivity assertion, holds with a constant C_rho in place of 1/2 when

\[
n\|h\|_\infty<\rho<\pi/2.
\]

Every cluster argument then stays inside the disk on which the branch of log cosh vanishing at zero is analytic, and |log cosh z|<=C_rho |z| squared there. The sum converges absolutely by n||h||_2 squared, even for noncompact Schwartz profiles.

For the actual smooth pressure source in (RG26),

\[
\|h\|_\infty\le C_f b_a a=O(a^{13/4}),
\qquad
\|h\|_2^2=O(a^{7/2}).
\]

Choose the already available sparse-exception cutoff n comparable to a^(-7/8). Then

\[
\boxed{\quad
\sup_{\text{retained record}}|W_n(h)|=O(a^{21/8}),\qquad
n\|h\|_\infty=O(a^{19/8}),\qquad
a\,\operatorname{diam}_{\rm coarse}(C)=O(a^{1/8}).
\quad}
\tag{RG41}
\]

The supremum bound is valid on each fixed compact complex set of macroscopic source coefficients. The guaranteed holomorphic radius in those coefficients grows at least as a constant times a^(-19/8). Only the small colors are integrated; the colors on larger clusters remain part of the record. Their possible exceptional-region modifications have the different field error O(a^(1/8)) proved in RI22.

More explicitly, for r fixed source directions with their smooth profiles fixed, the absolute conditional r-th connected response at zero is bounded by

\[
|\kappa_r(\varepsilon)|\,
n^{r-1}H_\infty^{r-2}H_2^2,
\qquad r\ge2,
\tag{RG42}
\]

where H_infinity is the largest infinity norm of their h profiles and H_2 the largest ell-squared norm. For odd r the response vanishes. To prove the estimate, bound r-2 cluster sums by n H_infinity and apply Cauchy--Schwarz to the other two, each with squared cluster-sum total at most n H_2 squared. At the specified cutoff and pressure normalization this is

\[
O\!\left(a^{\,21/8+(r-2)19/8}\right).
\]

This gives a finite physical range, a uniform complex source domain, and vanishing connected source responses for the conditional small-color integral. The sharper O(a^(7/2)) annealed source error and O(a^7) retained entropy error above remain useful because they exploit the actual distribution. Neither version supplies a local law for the extensive retained geometry.

## 6. Mesoscopic blocks with finitely many retained multipoles

Partition the fine lattice into cubes B of m sites per side and put ell=am<=1. For a fixed integer k>=0, retain

\[
Y_{B,\alpha}=\sum_{x\in B}(x-x_B)^\alpha\sigma_x,
\qquad |\alpha|\le k,
\tag{RG31}
\]

where x_B is a deterministic block corner. Let Q_{m,k} be the sigma-field of all these records. There are binomial(k+3,3) entries per block, with no assertion of independence or algebraic independence.

For each Schwartz f choose its physical Taylor polynomial T_{B,k} of degree k about the block center. Define

\[
c_B=|B|^{-1}\sum_{x\in B}
          \bigl(f(ax)-T_{B,k}(ax)\bigr),
\qquad
r_x=f(ax)-T_{B,k}(ax)-c_B .
\tag{RG32}
\]

Then sum_(x in B) r_x=0. The source with coefficients T_(B,k)(ax)+c_B is measurable with respect to Q_(m,k), because it is a polynomial of degree at most k on that block. Hence, putting

\[
F_a(f)=b_a\sum_x r_x\sigma_x,\qquad
M_{a,m,k}(f)=E[X_a(f)\mid Q_{m,k}],
\]

one has the exact identity

\[
X_a(f)-M_{a,m,k}(f)
=F_a(f)-E[F_a(f)\mid Q_{m,k}].
\tag{RG33}
\]

For fixed k, Taylor's integral remainder and a summable derivative seminorm give

\[
\sum_xr_x^2\le C_{k,f}\,a^{-3}\ell^{\,2k+2}.
\tag{RG34}
\]

The mean correction costs at most another constant factor. For a direct global justification, bound the Taylor remainder on a block by ell^(k+1) times the supremum there of the derivatives of order k+1. Since ell<=1, those suprema are bounded by a fixed weighted Schwartz seminorm, and summing their squared weights over the lattice gives C a^(-3).

Let L_B be the internal-edge Neumann graph Laplacian on B. As in CF21, its inverse on mean-zero functions obeys

\[
\langle r_B,L_B^+r_B\rangle\le C m^2\|r_B\|_2^2.
\]

Solve the divergence equation separately on each block. The resulting flow, including the source normalizer b_a, has total squared energy

\[
\mathcal E_a(f)
=b_a^2\sum_B\langle r_B,L_B^+r_B\rangle
\le C_{k,f}\,b_a^2a^{-5}\ell^{\,2k+4}.
\tag{RG35}
\]

The case m=1 has zero residual and needs no inverse. Whole-block truncation followed by the same summable bound gives the infinite Schwartz-source statement.

Original-state Gaussian domination CF13 gives

\[
Ee^{sF_a(f)}\le e^{s^2\mathcal E_a(f)/(2\beta_c)}.
\]

Cauchy--Schwarz and conditional Jensen, exactly as in CF16, therefore give (RG2) for the true conditional residual with

\[
\epsilon_a(f)^2=\frac{4\mathcal E_a(f)}{\beta_c}.
\tag{RG36}
\]

Together with the pressure source bound this proves every assertion of Sections 2--3 for Q_(m,k), with (RG3).

### Scale window

At actual pressure normalization, ell comparable to a^theta and fixed k give

\[
\epsilon_a^2=O\!\left(a^{(2k+4)\theta-1/2}\right).
\tag{RG37}
\]

If the exponent is positive, the field residual is O(epsilon_a) in every fixed Lr, the annealed source and cumulant errors are O(epsilon_a squared), and both retained-marginal entropy errors are O(epsilon_a to the fourth power). Integer rounding of m is harmless when 0<theta<1.

For k=0 this recovers the block-sum window theta>1/8 at the actual pressure scale, now with quadratic source error. The earlier choice theta=1/3 gives

\[
\epsilon_a^2=O(a^{5/6}),\qquad
D(\nu_X\|\nu_M)+D(\nu_M\|\nu_X)=O(a^{5/3}).
\tag{RG38}
\]

Retaining moments through degree 1 permits 1/12<theta<1. In general, for every fixed 0<theta<1 a finite k suffices. This conclusion concerns any fixed finite collection of Schwartz tests, whose required derivative seminorms can depend on k. It does not pass to a mesh-dependent unbounded degree k without additional derivative control.

For comparison, at a pure-power normalizer b_a=c a^(3-Delta),

\[
\epsilon_a^2\le C\,a^{1-2\Delta}\ell^{\,2k+4}.
\tag{RG39}
\]

This flow estimate itself requires no pressure assumption. To infer the uniform generating-function, cumulant, and tilted-entropy conclusions at that normalizer, the uniform source budget sup_a a^(-3)P(b_a)<infinity is additionally needed, as in SG3. It is not silently supplied for an unknown candidate exponent.

## 7. What this pays in a constructive strategy

The source-dependent integration of the eliminated variables is now quantitatively harmless for original smooth observables, including finite source tilts and all fixed connected responses. This holds even when the retained random geometry has unproved long-range cumulants. The statement is stronger than a first-order replacement in field Lr: conditional centering pays the quadratic gain, and pushing to the retained record pays a further quadratic gain in relative entropy.

The multipole construction also separates the physical block size from the choice to retain only its total spin. A finite extra set of block moments can pay higher Taylor remainders while the original Gaussian flow controls the eliminated part.

The remaining constructive obligation is the law of the retained variables and the nonlinear conditional predictor itself. None of the following has been inferred:

* a uniform spatial tail for the finite-posterior susceptibility;
* a local expression or stable interaction norm for the retained density;
* a fixed-degree renormalization map closed under successive integrations;
* nonzero pressure tangents, their uniqueness, a constant pure-power amplitude, or special conformal covariance.

In the replica representation the original critical behavior can reside entirely in the retained geometric/background record. An error estimate for integrating its conditionally centered color variables does not remove that behavior or identify it.

## Source and derivation record

* [conditional-fluctuation.md](conditional-fluctuation.md), CF13--CF16 and CF21--CF23: original-state Gaussian domination, direct infinite-posterior centering, and the block-Neumann flow. The new multipole construction uses the same explicit flow with a higher Taylor remainder.
* [source-growth.md](source-growth.md), SG4--SG6 and SG19--SG21: the uniform original source envelope at b_a=P inverse(a cubed), giving the compact-source exponential control used here.
* [pressure-record-selection.md](pressure-record-selection.md), RS3: the already sourced actual bound P(h)>=c h^(4/3), and hence b_a<=C a^(9/4).
* [residual-integrability.md](residual-integrability.md), RI10--RI17 and RI27: the actual-marginal infinite augmentation, its conditional color action, geometry-measurable deletion, and the fourth-cumulant decomposition.

All new assertions are derived above from these displayed inputs. No independent audit, formal verification, numerical evidence, or claim of literature novelty is made.
