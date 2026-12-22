# One local sparse field carries every Schwartz observable

Date: 2026-10-28 (America/Los_Angeles). Twelfth exploration batch, continuing main c57b8aa9f61e0632805d176b9c71d14f48c480ec. The complete unit ENTRY was read. This is an author derivation from the new periodic hidden-mass theorem, without independent mathematical review or a claim of historical novelty.

## 1. Result and its precise dependence

The input of this note is the actual-model theorem in [normalization-10.md](normalization-10.md), PM2–PM19: for every fixed integer spacing m at least 2, deleting the periodic point set Q_m=(m Z)^3 from the original nearest-neighbor lattice leaves a graph H_m whose zero-field Ising susceptibility at the original beta_c is finite. Its correlation G_m has an exponential tail. The arbitrary-field comparison gives the same upper covariance bound in the hidden conditional model for every retained spin configuration.

This note does not re-prove that strict critical-point comparison. Its published-input scope and local-current argument remain those of normalization-10. If that input is revised, every use of its hidden susceptibility and exponential tail below must be revised correspondingly.

The new consequence is a single, source-independent map from the sparse point record to a random tempered distribution. It uses local nonlinear functions of the actual retained spins. The original field and this local sparse field become equal in probability in one fixed weighted negative Sobolev norm, and indeed their difference tends to zero in every finite L^p norm. The hidden part satisfies a stronger exponential concentration bound separately for every record.

Therefore the complete fields have exactly the same subsequential limits and the same full-sequence convergence question in S'. Once either field family is tight, all fixed Schwartz mixed moments are uniformly integrable and transfer as well. This is a statement about all sources through one field map; a different coarse model is not selected for each probe. Tightness, nonzero nonlinear amplitude, rotation invariance and conformal covariance are not proved here.

## 2. Original field and a fixed Hilbert space

Fix the original amplitude c_Phi>0 and candidate exponent

\[
 \frac12<\Delta<1,\qquad b_R=c_{\Phi}R^{\Delta-3},\qquad R\ge1.
\tag{SF1}
\]

The exact field at mesh a=R^{-1} is

\[
 \Phi_R=b_R\sum_{x\in\mathbb Z^3}\sigma_x\delta_{x/R}.
\tag{SF2}
\]

This is the prescribed pure-power normalization. No actual variance enters b_R. Set

\[
 q>\frac52,\qquad \rho>3,\qquad
 w_\rho(u)=(1+|u|^2)^{-\rho/2},\qquad
 \|T\|_{q,\rho}=\|w_\rho T\|_{H^{-q}(\mathbb R^3)}.
\tag{SF3}
\]

The space of distributions with finite norm (SF3) is a separable Hilbert space, denoted H_{q,rho}. Multiplication by w_rho identifies it with H^{-q}. It embeds continuously into the strong tempered-distribution space: for every bounded set B of Schwartz functions,

\[
 \sup_{f\in B}|T(f)|
 \le\|T\|_{q,\rho}
       \sup_{f\in B}\|w_\rho^{-1}f\|_{H^q}<\infty.
\tag{SF4}
\]

Every lattice field whose spin coefficients are bounded belongs to this Hilbert space at each fixed R. Indeed delta_u has a position-independent finite H^{-q} norm for q>3/2, and

\[
 \sum_x w_\rho(x/R)\le C_\rho R^3.
\tag{SF5}
\]

The choice rho>3 permits absolute summation; it is not a critical regularity threshold for a limiting Ising field. The stronger q>5/2 will permit a first-order displacement of lattice atoms.

## 3. Uniform conditional concentration of the entire hidden field

Write Q_m=(m Z)^3, H_m=Z^3 minus Q_m, and let Qcal_m be the sigma algebra of the retained spins. For a retained configuration eta define

\[
 k_x(\eta)=E[\sigma_x\mid\mathcal Q_m](\eta),\qquad
 \Xi_{R,m}=E[\Phi_R\mid\mathcal Q_m]
          =b_R\sum_x k_x(\eta)\delta_{x/R}.
\tag{SF6}
\]

For x in Q_m, k_x=eta_x. The conditional expectation in (SF6) is also a Bochner conditional expectation in H_{q,rho}, since the deterministic absolute bound (SF5) is finite at fixed R.

The adopted hidden susceptibility is

\[
 \chi_m=\sup_{x\in H_m}\sum_{y\in H_m}G_m(x,y)<\infty.
\tag{SF7}
\]

PM17–PM19 give, for every actual record eta and every real summable coefficient sequence z,

\[
 E\left[\exp\!\left(\sum_{x\in H_m}z_x
               (\sigma_x-k_x(\eta))\right)\middle|\eta\right]
 \le \exp\!\left(\frac{\chi_m}{2}\sum_x z_x^2\right).
\tag{SF8}
\]

This uses entrywise DSS and absolute values followed by the Schur bound, as in PM18. No additional signed Loewner comparison is needed.

Here is an infinite-dimensional consequence with a trace that is explicitly finite. Represent H^{-q} by the isometry T maps to (1-Delta_Laplace)^{-q/2}T in L^2. For each hidden x put

\[
 v_x=b_R w_\rho(x/R)(1-\Delta_{\rm Laplace})^{-q/2}\delta_{x/R},
 \qquad
 Q=\chi_m\sum_{x\in H_m}v_x\otimes v_x.
\tag{SF9}
\]

The symbol Q in (SF9) is an operator, distinct from the retained set Q_m. It is positive and trace class, with

\[
 d_{R,m}:=\operatorname{Tr}Q
 =C_q\chi_m b_R^2\sum_{x\in H_m}w_\rho(x/R)^2
 \le C_{q,\rho}c_{\Phi}^2\chi_m R^{2\Delta-3}.
\tag{SF10}
\]

For a Hilbert test vector u, the coefficients inner-product(u,v_x) are summable by (SF5) and q>3/2. Thus (SF8) proves that the Hilbert-valued residual Z corresponding to Phi_R minus Xi_{R,m} has conditional sub-Gaussian proxy Q:

\[
 E[e^{\langle u,Z\rangle}\mid\eta]
 \le e^{\langle u,Qu\rangle/2}.
\tag{SF11}
\]

For clarity, the norm concentration is derived rather than inferred from individual coordinate tails. For a finite-rank orthogonal projection P and an auxiliary standard Gaussian vector g in its range, Gaussian randomization and (SF11) imply

\[
 E[e^{s\|PZ\|^2}\mid\eta]
 \le E_g e^{s\langle g,PQP g\rangle}
 =\det(I-2sPQP)^{-1/2}.
\tag{SF12}
\]

Take s=(4d_{R,m})^{-1}. All eigenvalues of 2sPQP lie in [0,1/2], and minus log(1-u) is at most 2u there. Hence the logarithm of the last expression is at most 2s Tr(PQP), and therefore at most 1/2. Increasing the projections to the identity and using monotone convergence gives

\[
 \boxed{
 E\left[\exp\!\left(
 \frac{\|\Phi_R-\Xi_{R,m}\|_{q,\rho}^{\,2}}{4d_{R,m}}
 \right)\middle|\eta\right]\le e^{1/2}.
 }
\tag{SF13}
\]

In particular, for every t>0 and every finite p>0,

\[
 \sup_\eta\Pr(\|\Phi_R-\Xi_{R,m}\|_{q,\rho}>t\mid\eta)
 \le e^{1/2}e^{-t^2/(4d_{R,m})},
\]
\[
 \sup_\eta E[\|\Phi_R-\Xi_{R,m}\|_{q,\rho}^p\mid\eta]^{1/p}
 \le C_p\sqrt{d_{R,m}}.
\tag{SF14}
\]

The bounds hold for every record because the hidden kernel in PM19 is defined uniquely for every record. They do not state that the retained marginal itself is massive or satisfies a comparable concentration inequality.

## 4. A local field supported only on the retained points

The exponential hidden covariance tail gives a local approximation to k_x. For hidden x, let k_x^[r](eta) be the spin mean at x in the hidden graph restricted to its lattice ball of radius r, using the actual fields from retained spins incident to that ball and free hidden boundary. For retained x set k_x^[r]=eta_x. This is an odd function of eta, bounded in absolute value by one, depending only on retained spins at distance at most r+1 from x.

Interpolating the outside hidden boundary spins, then using PM17, bounds the error by the same hidden covariance tail. Equivalently use the local-kernel construction in [interface-boundary-04.md](interface-boundary-04.md). There are finite constants C_m and xi_m, allowed to depend on m, for which

\[
 \sup_{x,\eta}|k_x(\eta)-k_x^{[r]}(\eta)|
 \le\epsilon_m(r),\qquad
 \epsilon_m(r)\le C_m e^{-r/(2\xi_m)}.
\tag{SF15}
\]

Increasing C_m covers small radii and the one-step boundary incidence. This construction does not assume favorable retained configurations.

Partition the entire lattice into the half-open integer cells

\[
 C_z=z+\{0,\ldots,m-1\}^3,\qquad z\in Q_m,
 \qquad A_z^{[r]}(\eta)=\sum_{x\in C_z}k_x^{[r]}(\eta).
\tag{SF16}
\]

Define the single coarse field

\[
 \boxed{
 \Psi_{R,m,r}=b_R\sum_{z\in Q_m}A_z^{[r]}(\eta)\delta_{z/R}.
 }
\tag{SF17}
\]

Its coefficient A_z^[r] has absolute value at most m^3, is odd, and depends only on the actual point record within distance r+3m+1 of z. The map is covariant under translations by Q_m and is fixed before any test function is chosen. The half-open-cell convention need not preserve all cubic symmetries at finite mesh; the estimate below pays its disappearing displacement error.

The local-mean error, before collapsing cell atoms, satisfies

\[
 \left\|b_R\sum_x(k_x-k_x^{[r]})\delta_{x/R}\right\|_{q,\rho}
 \le C_{q,\rho}c_{\Phi}R^\Delta\epsilon_m(r).
\tag{SF18}
\]

To bound cell collapse, note that for q>5/2 the map
u maps to w_rho(u)(1-Delta_Laplace)^(-q/2) delta_u has a first Hilbert derivative. The derivative of its delta factor has finite position-independent norm, because the integral of |k|^2(1+|k|^2)^(-q) in three dimensions is finite. The logarithmic derivative of w_rho is bounded. Therefore, whenever |u-v| is at most a fixed constant,

\[
 \|w_\rho(u)\delta_u-w_\rho(v)\delta_v\|_{H^{-q}}
 \le C_{q,\rho}|u-v|w_\rho(u).
\tag{SF19}
\]

Assume m/R at most 1. Applying (SF19) to every x in C_z, using |k_x^[r]| at most one and (SF5), gives

\[
 \left\|b_R\sum_z\sum_{x\in C_z}k_x^{[r]}
                 (\delta_{x/R}-\delta_{z/R})\right\|_{q,\rho}
 \le C_{q,\rho}c_{\Phi}m R^{\Delta-1}.
\tag{SF20}
\]

Combining (SF14), (SF18) and (SF20) yields the explicit field estimate

\[
 \boxed{
 \|\,\|\Phi_R-\Psi_{R,m,r}\|_{q,\rho}\,\|_{L^p}
 \le C_{p,q,\rho}c_{\Phi}
 \left[\sqrt{\chi_m R^{2\Delta-3}}
       +R^\Delta\epsilon_m(r)+mR^{\Delta-1}\right].
 }
\tag{SF21}
\]

All deterministic terms are uniform in eta. The first term is conditionally uniform in eta. None of the terms divides by a fourth defect or a Binder ratio.

## 5. One full-real-scale schedule works for the complete field

Use the nested spacings m_j=2^j and the slow diagonal of PM32. Enlarge each threshold R_j further so that R_j is at least exp(m_j). Then the same piecewise-constant choice m(R)=m_j satisfies

\[
 m(R)\longrightarrow\infty,\qquad
 m(R)\le\log R,\qquad
 \chi_{m(R)}R^{-7/12}\log(2+R)\longrightarrow0.
\tag{SF22}
\]

The last displayed convergence follows directly from the 2^{-j} bound in PM32; the schedule is defined on every sufficiently large real R. Taking, for example,

\[
 r(R)=\left\lceil 2\xi_{m(R)}
          [4\log(2+R)+\log(2+C_{m(R)})]\right\rceil
\tag{SF23}
\]

gives epsilon_{m(R)}(r(R)) at most R^{-4}, up to an inessential fixed factor. The other PM32 locality condition, with its finite constants enlarged if necessary, gives r(R)/R tending to zero. Thus the point density m(R)^{-3} tends to zero, and the dependence radius of each coarse coefficient tends to zero in physical units.

For every fixed Delta in (1/2,1), all three terms in (SF21) vanish. In the hidden term, the largest candidate exponent is bounded by

\[
 \chi_{m(R)}R^{2\Delta-3}
 =o\!\left(\frac{R^{2\Delta-29/12}}{\log(2+R)}\right),
 \qquad 2\Delta-29/12<-5/12.
\tag{SF24}
\]

The local error is O(R^{Delta-4}); the cell displacement is O(log(R) R^{Delta-1}). Hence, writing Psi_R for (SF17) with this schedule,

\[
 \boxed{
 \|\,\|\Phi_R-\Psi_R\|_{q,\rho}\,\|_{L^p}\longrightarrow0
 \quad\hbox{for every finite }p>0.
 }
\tag{SF25}
\]

The same schedule works for all fixed Schwartz probes simultaneously because no probe enters (SF21). It works uniformly for Delta in any fixed compact subinterval of the candidate range and c_Phi in any bounded interval. The schedule does not assert an effective power law for m(R), chi_m or xi_m.

## 6. Full field convergence and the mixed-moment hierarchy

### 6.1 Equality of the tightness and limit questions

Fix any sequence R_n tending to infinity. Equation (SF25) gives Phi_{R_n} minus Psi_{R_n} tending to zero in probability in the separable Hilbert space H_{q,rho}. Its laws converge weakly to the point mass at zero and are tight there. The continuous embedding (SF4) makes these difference laws tight and convergent to zero in S' as well.

If either field family on this sequence is tight in S', addition of compact sets gives tightness of the other: take one compact set for that family and a second compact set for the difference, then add them. Any joint subsequential limit has zero difference, since the difference tends to zero in probability. Consequently both field families have the same subsequential limit laws. In particular,

\[
 \boxed{
 \Phi_R\Rightarrow\Phi\text{ in }\mathcal S'\text{ as }R\to\infty
 \quad\Longleftrightarrow\quad
 \Psi_R\Rightarrow\Phi\text{ in }\mathcal S'\text{ as }R\to\infty.
 }
\tag{SF26}
\]

The statement is along the full real scale, because the preceding argument applies to every real sequence. It does not assert that either side has yet been proved. Equality of field limits is stronger than equality for one radial source or a fixed finite list of scalar observables.

### 6.2 Tightness pays uniform integrability for every fixed moment

Suppose either family is tight along a given sequence. By the previous subsection the original Phi family is tight. The uniform-integrability argument in this subsection is the standard positive-source Ising moment argument, supplied explicitly for the all-probe transfer; it is not a new general moment theorem.

Let f_1,...,f_n be any fixed real Schwartz functions. Here is a smooth positive majorant with the exact scope needed. Take a nonnegative smooth partition of unity chi_k, k at least zero, with chi_0 supported in a fixed ball and, for k at least one, chi_k supported in the annulus 2^{k-1} at most |x| at most 2^{k+1}. Choose it with derivative bounds of order 2^{-k|alpha|} and finite overlap. Put F=sum_i |f_i| and a_k=sup_{supp chi_k} F. The numbers a_k decrease faster than any inverse power of 2^k. Thus

\[
 g(x)=e^{-\sqrt{1+|x|^2}}+\sum_{k\ge0}a_k\chi_k(x)
\]

is a strictly positive Schwartz function, since the series is locally finite and each derivative has the required rapid decrease. Whenever chi_k(x)>0, a_k is at least F(x); summing the partition gives g(x) at least F(x). This establishes the majorant without differentiating an absolute value.

Write X_R(g)=Phi_R(g), S_R(g)=E X_R(g)^2. The original positive-source Lee–Yang/GHS bound gives

\[
 E X_R(g)^4\le3S_R(g)^2.
\tag{SF27}
\]

Paley–Zygmund applied to X_R(g)^2 therefore gives

\[
 \Pr\{|X_R(g)|\ge\sqrt{S_R(g)/2}\}\ge\frac1{12}.
\tag{SF28}
\]

Tightness of this scalar evaluation forces sup_R S_R(g) to be finite on the sequence. The positive-source sub-Gaussian bound consequently bounds every even moment of X_R(g). Expanding even moments of the original signed source, and using the nonnegative zero-field spin correlations term by term, yields

\[
 E|\Phi_R(f_i)|^{2p}
 \le E|\Phi_R(g)|^{2p}
 \le C_p S_R(g)^p,
 \qquad p\in\mathbb N.
\tag{SF29}
\]

The first inequality does not follow from a pathwise domination of signed spin sums; its justification is GKS for the expanded ordinary moments. Conditional Jensen gives the same moment bounds for Xi_{R,m}(f_i). The deterministic localization and collapse errors (SF18)–(SF20), paired through (SF4), give bounded moments for Psi_R(f_i) too.

Finally (SF25) implies that Phi_R(f_i) minus Psi_R(f_i) tends to zero in every L^p. Expand the difference of two products by telescoping and apply Holder with the uniform higher moments just obtained. This proves

\[
 \boxed{
 E\prod_{i=1}^n\Phi_R(f_i)
 -E\prod_{i=1}^n\Psi_R(f_i)\longrightarrow0
 \quad\hbox{for every fixed }n\text{ and }f_1,\ldots,f_n,
 }
\tag{SF30}
\]

on every tight sequence. If the common field law converges along that sequence, uniform integrability also proves convergence of these moments to the corresponding moments of the limit. The nonnegative envelope may depend on the finite list of probes, as permitted by the original moment quantifiers. The coarse field map and its scale schedule do not.

This observation removes a separate moment-transfer obligation between the two field descriptions after tightness is known. It does not establish tightness itself, and it does not justify unconditionally multiplying a vanishing source error by arbitrarily high moments of an unbounded field family.

## 7. Meaning for the nonradial and conformal route

The original nonradial mixed-source problem can now be posed on one actual point marginal with local nonlinear reconstruction. Any full-real-scale limit obtained there is the limit of the original critical field at the same fixed pure-power amplitude. On a tight family, every fixed mixed Schwinger distribution is the same in the two descriptions by (SF30). Non-Gaussianity, any established rotation covariance, and any established Mobius covariance of that common limiting field consequently transfer without a separate radial tomography argument.

The map is not an exact finite-mesh conformal transformation, and finite-mesh reflection positivity is not claimed for the coarse field. Its role is a vanishing Hilbert-distance replacement of the original field. The retained point marginal remains the actual critical marginal; none of (SF13), (SF21) or (SF30) supplies its collective amplitude, selects Delta, or proves an invariance absent from the original model.

## 8. Exploration and source boundary

The initial matrix-deformed Dirichlet–Student route was explored but did not produce an anisotropy-decay estimate. Its bounded affine scores would also be compatible with the radial-blind positive-tensor example in symmetry-10, so a cosmetic matrix reformulation is not included as a result.

A proposed shortcut through Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, was explicitly withdrawn before use. The paper's Theorems 1–2 and the weighted first-zero proof were read, but the complete frozen [zero-order-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/zero-order-transfer.md), blob 1582a52827b76ebb77e7dd820f0bb16058c9334e, already records the unresolved auxiliary-induction dependency and the primary BCS counterexample. No all-order coupling monotonicity or raw first-zero order is imported into this note. The separate frozen sharp sixth-matching result also was not relabelled as a new consequence.

The actual inputs used here are PM's hidden mass and conditional bounds, the consequent local-mean approximation also developed in interface-boundary-04, and the original GKS and positive-source Lee–Yang/GHS moment bounds. The Hilbert trace construction, conditional exponential norm bound, source-independent cell field and all-probe transfer are derived above. No mathematical numerical test was used, and no independent review verdict is asserted.
