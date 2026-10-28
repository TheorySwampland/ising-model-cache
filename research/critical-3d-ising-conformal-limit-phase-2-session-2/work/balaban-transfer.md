# What the Bałaban route contributes to this Ising exploration

Updated: 2026-10-28. This is a synthesis of the calculations in this unit, with explicit limits on the analogy. The exact critical nearest-neighbor Z^3 Ising proposition remains the target. Section 7 records the new uniformly massive separator integration and complete local-action result; the earlier dimer obstruction remains valid for its different block map.

## 1. The transferable proof architecture

Bałaban's 1988 paper *Convergent renormalization expansions for lattice gauge theories* describes an inductive class of complete effective densities, including large-field regions, preserved by the renormalization transformation. That is the useful organizing principle here: one must state a class of effective objects with quantitative estimates that survive the next integration. A single formally correct block transformation does not establish such closure. See the primary [publisher record and abstract](https://link.springer.com/article/10.1007/BF01217741).

The 1989 large-field paper explicitly concerns localization, exponentiation, and bounds for the large-field operation; its scope is ultraviolet stability as formulated in its theorem. No conclusion about the Ising critical fixed point, full continuum uniqueness, or special conformal covariance is imported from it. See [the primary record](https://link.springer.com/article/10.1007/BF01238433).

For this unit the resulting concrete questions are:

1. What is the exact conditional law of the variables being eliminated?
2. Which estimates hold uniformly in the retained record, and which hold only after averaging over that record?
3. Do the estimates control spatial tails and higher connected responses, or only a total variance?
4. Does the effective measure produced by one step satisfy assumptions allowing the next step?
5. Can a normalization be selected with tightness, nondegeneracy, a constant pure-power amplitude, and a unique limit?

The calculations in Sections 2--6 pay parts of questions 1--3 and supply a scalar interface for question 5. The new Section 7 proves a specified repeated-step closure inside a fixed massive original separator network, and an exact finite-range block core with an exponentially small distant remainder. Closure of that strong core under genuinely new coarse transformations in question 4 remains open.

## 2. An exact block calculation and a genuine worst-record obstruction

The paired variables in [conditional-fluctuation.md](conditional-fluctuation.md) are

\[
q_z=(\sigma_{2z_1,z_\perp}+\sigma_{2z_1+1,z_\perp})/2,
\qquad
p_z=(\sigma_{2z_1,z_\perp}-\sigma_{2z_1+1,z_\perp})/2.
\]

On the active set A(q)={z:q_z=0}, the staggered eliminated spin tau_z=(-1)^{z_1}p_z has an exact conditional ferromagnetic Ising law with couplings (beta,2 beta,2 beta) and field

\[
h_z(q)=\beta(-1)^{z_1}(q_{z-e_1}-q_{z+e_1}).
\]

The effective weight of q therefore contains the full partition function of this induced, inhomogeneous model. This identifies the actual nonperturbative object that an inductive density theorem would have to control.

In every finite free box made of whole pairs, q identically zero is a positive-probability record. At beta_c its conditional model dominates an isotropic critical Ising model in its two-point correlations. Critical susceptibility divergence then rules out an exponential conditional covariance bound with constants uniform over all finite boxes and all records. The statement is about finite positive-probability records; an infinite identically-zero event is not used.

Thus a proposal that treats every eliminated fiber as uniformly massive fails for this exact block map. An averaged scheme, or a scheme that isolates and controls exceptional records, remains possible. The explicit finite-energy bounds on probabilities of zero records do not yet beat the entropy of all possible connected exceptional sets.

## 3. The positive estimate is averaged, and it controls smooth observables

The edge-flow Gaussian domination estimate gives, directly in the prescribed infinite free state,

\[
\mathbb E\operatorname{Var}\!\left(\sum_z t_zp_z\mid q\right)
 \le\frac1{4\beta_c}\sum_z t_z^2.
\tag{BT1}
\]

This uses conditional expectation as an L2 projection. It does not require a claim that every fiber mixes rapidly. The conditional-centered variables also have fixed-order sub-Gaussian moment estimates.

For a smooth field with candidate scaling dimension Delta, replacing a test function by its average in a block of physical side ell gives

\[
\|\Phi_a(f)-Q_{a,m}(f)\|_{L^r}
 \le C_{r,f}\ell^2a^{1/2-\Delta},
\qquad \ell=am.
\tag{BT2}
\]

This follows by solving a local discrete divergence equation for the zero-average source and paying its flow energy. Choosing ell comparable to a^{1/3} makes the error vanish for every Delta in the entire target interval (1/2,1). All fixed moment orders are controlled. The estimate is for a shrinking physical mesoscopic scale; it does not authorize eliminating a fixed positive physical scale with this bound.

On compatible finite tori, ferromagnetic sign structure after staggering strengthens (BT1) to a uniformly bounded averaged absolute conditional susceptibility. The remaining locality question is whether its spatial tails are uniformly tight as the torus grows. Bounded total mass alone does not answer that question.

## 4. Pressure is an exact scalar interface, not a solved RG flow

The source estimate in [source-growth.md](source-growth.md) is

\[
\log\mathbb E e^{\sum_xh_x\sigma_x}
 \le\sum_xP(|h_x|),\qquad P(h)=p(h)-p(0).
\tag{BT3}
\]

It follows from chessboard dissemination and ferromagnetic monotonicity. It is an exact statement for the original lattice measure. Setting b_a=P^{-1}(a^3) makes a^{-3}P(b_a)=1 and yields tightness of b_a sum_x sigma_x f(ax), all mixed-moment subsequential convergence, and a global L1+L2-squared source estimate.

This is a useful normalization with no unknown exponent in its definition. Three additional assertions remain separate: the limit must be nonzero; b_a must approach a fixed constant times a^{3-Delta}; and all sequences of meshes must select the same law.

The exact drift identity in [pressure-scaling.md](pressure-scaling.md),

\[
\frac{d}{d\log a}\log\frac{b_a}{a^{3-\Delta}}
 =\Delta-\Delta_{\rm eff}(a),\qquad
\Delta_{\rm eff}(a)=3-\frac{3P(b_a)}{b_aP'(b_a)},
\tag{BT4}
\]

is one place where the multiscale viewpoint becomes precise: a convergent logarithmic primitive is needed to remove slowly varying amplitude drift. Convergence of the effective exponent alone is weaker.

There is also a nonlinear payoff. If one proves P(h)<=C h^p with 6/5<p<3/2 and a variance lower bound at b_a=c a^{3/p}, then every tangent is non-Gaussian. Lee--Yang turns the same inputs into an explicit strictly negative fourth-cumulant bound. Neither the pressure power nor the matching variance has been proved here.

## 5. A separate symmetry route inspired by the Yang--Mills discussion

The pinned RP1 manuscript suggested comparing the same correlation in coordinate and diagonal OS spaces. The direct Mellin proof in [reflection-route.md](reflection-route.md) supplies the needed statement without adopting the manuscript's general theorem. In [pressure-tangent.md](pressure-tangent.md), the actual nearest-neighbor lattice supplies the two types of mirror: the plane vertices separate the two open half-spaces, so conditioning on those vertices makes the RP form a conditional square.

All pressure-normalized tangents consequently have full polynomial spectral wedges H_i>=|P_j|. This is already useful before nondegeneracy has been established. It is not a physical mass gap and is not the full Euclidean spectral cone.

For an already supplied regular Ising-type hierarchy with the stated covariance/contact/point-insertion inputs, the same planar inequalities suffice for the existing spectral-cutoff argument. Its complex-angle growth is bounded by a constant times (1+|b|)exp(3|b|). Quarter-turn symmetry makes nonconstant modes start at angular frequency 4, so this growth eliminates them. The fixed-mollifier angular conclusion follows without varying the original mollifier. The hierarchy inputs and their provenance are explicitly listed in the proof note.

## 6. Research decisions supported by this batch

An unresolved continuation of the dimer map is **spatial tightness and higher connected responses of averaged fibers**, followed by stability of the resulting effective class under a second integration. Uniform mass of every fiber cannot be the induction premise for that block map. The new primary constructive direction in Section 7 instead changes the eliminated geometry and obtains a uniform mass theorem before addressing the strong retained core.

The pressure branch should target **same-scale nondegeneracy and boundary magnetization**, since

\[
P(h)\le h m_R^+(0)+\tfrac12h^2\chi_R
\tag{BT5}
\]

separates the covariance payment from the wired-boundary response. A variance estimate can pay the second term at the corresponding mesh; it does not pay the first.

The follow-up [pressure-rotation-bridge.md](pressure-rotation-bridge.md) pays **the bridge from actual compact tangents to regular point-insertion hierarchies**, adopting the specifically named frozen covariance and hierarchy theorems. Its exact identity Phi_a=sqrt(v_a)X_a transfers every nonzero pressure tangent to an actual fixed-bump unit-variance tangent; the zero branch is proved to be the zero field. The resulting rotation statement is now for actual pressure tangents, with those frozen proof dependencies stated. Nondegeneracy and special conformal covariance remain open.

The further [pressure-entropy-criterion.md](pressure-entropy-criterion.md) shows that bounded scalar block-sum boundary entropy would itself prevent collapse of pressure normalization. Combined with a two-sided pressure power, the same entropy premise gives non-Gaussian pure-power tangents with no separately assumed variance exponent. These scalar inputs are unproved; they make the next target more specific.

The target theorem still additionally requires a unique nonzero pure-power limit, non-Gaussianity at that normalization, full OS including clustering, smooth separated moments, the normalized two-point function, and special conformal covariance. None is inferred merely from the existence of a block transformation or from a UV stability analogy.

## 7. A massive hidden network and a complete local block density

The 2026-10-28 continuation makes the Bałaban organizing principle more concrete. It eliminates the **separator network itself**,

\[
\Sigma_m=\{x:x_i\in m\mathbb Z\text{ for some }i\},\qquad m\ge3,
\]

and retains the complete spin configuration in each open cell. This differs from eliminating dimer fluctuations or the critical bulk interiors. The exact integer six-type nonbacktracking certificate in [balaban-separator-mass.md](balaban-separator-mass.md), combined with the already paid \(4\tanh\beta_c<1\) and the public Ding--Song--Sun theorem, proves

\[
\sup_x\sum_{y:d(x,y)\ge r}
\operatorname{Cov}_{\Sigma_m,b}(\sigma_x,\sigma_y)
\le105(2895/2956)^r,\qquad r\ge1,
\tag{BT6}
\]

uniformly over finite subgraphs, all real fields, all weakened bonds and all exterior records. Its full covariance row is less than 104. Plane intersections are included; there is no exceptional-record exclusion.

[Balaban local action](balaban-interface-locality.md) then uses the exact identity

\[
\log Z_A(b,J)
=\sum_{x\in A}\log(2\cosh b_x)
 +\sum_{e\subset A}J_e\int_0^1
       \langle\sigma_{e_-}\sigma_{e_+}\rangle_{tJ,b}\,dt
\tag{BT7}
\]

and a local-ball telescope to represent the **complete** induced interaction. The local potential has an exponentially weighted diameter norm bounded uniformly in volume and record. Exact integrations along arbitrary nested subsets of one fixed \(\Sigma_m\) stay in this represented class, without accumulating a scale-count factor: the cumulative hidden pair graph supplies the same estimate at each stage.

Grouping the retained spins into entire cell configurations gives, for \(m\ge12\),

\[
H_{\rm eff,m}
=H_{\rm core,m}+W_m+\mathrm{constant},\qquad
\operatorname{range}_{\rm block}H_{\rm core,m}\le1,\qquad
\|W_m\|_{a,\rm block}\le C m^3e^{-cm}.
\tag{BT8}
\]

Every core interaction touches at most eight adjacent cells and may be strong. All induced many-spin terms are kept. The small remainder uses an exponential **diameter** norm, not a polymer-volume or Walsh-coefficient norm. This is the new quantitative density structure for the original model.

Two complementary calculations make the iteration target sharper.

* [Joint source composition](balaban-source-composition.md) works in the algebra of Taylor coefficients through degree \(N\). Formal exponential, conditional expectation and formal logarithm form an exact semigroup. All mixed coefficients at the terminal scale are exact, regardless of inserted intermediate scales. A degree-uniform remainder allows \(N(a)=O(\log(1/a))\) and reaches physical block side \(\ell=\eta a^{1/10}\) at pressure normalization with arbitrary prescribed power accuracy. On the new massive network, a conditional-mean source plus the exact sourced reconstruction kernel already has symmetric KL error \(O(a^3/m^2)\).
* [Retained response](balaban-retained-action.md) proves \(\operatorname{tr}(H_m/m)^3\le C\) for the actual thick-block boundary Hessian. Its exact nested response pieces satisfy \(\sum_j\operatorname{tr}(Q_j/m)^3\le C\), so at most \(C\epsilon^{-3}\) strong modes occur across all stages at the common outer scale. One outer-record-dependent subspace controls their total response; a deterministic record-independent coarse subspace is not yet supplied.

The thin-film specialization additionally replaces the **whole actual exterior marginal** on a fixed pressure-sized component by a finite-range positive density with total-variation error \(O(h^{10/9})\); the complete dyadic pressure replacement has the same relative error. Critical correlations of that finite-range density remain to be estimated.

The next step is the evolution of the strong finite-range core in (BT8), together with the record dependence and nonlinear response of its retained modes. The fixed-network theorem must not be extended to an accumulating deleted union that approaches the full critical graph without a new mass estimate. Nor may the many-spin visible action be fed into a pair-Ising covariance theorem. The present batch pays actual conditional integration, full interaction locality and specified composition laws; it does not construct the critical fixed point or settle the full conformal limit.
