# Research status — Phase 2, session 2

Date: 2026-10-27. Task type: exploration. Lead: Lacia. The complete unit [ENTRY.md](../ENTRY.md) was read before research. This record reports written derivations; it does not claim independent review, Lean verification, or literature novelty.

## 1. Exact target and present verdict

The target is the entire proposition in [input/problem.md](../input/problem.md): the critical nearest-neighbor ferromagnetic Ising model on Z^3, unit coupling, zero field, the prescribed infinite-volume free-box state, and a fixed normalization

\[
\Phi_a(f)=c a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax),
\qquad \tfrac12<\Delta_\sigma<1,
\]

with convergence in S' along **all** a down to zero, convergence of every mixed Schwartz moment, the full listed OS properties including clustering, non-Gaussianity, smooth separated n-point functions, normalized two-point function, and full Möbius covariance with the stated domain qualifications.

**The full proposition is neither proved nor rigorously negated.** This batch supplies actual-model estimates and several explicitly conditional bridges. It does not count a chosen normalization, a possible zero tangent, or a conditional rotation theorem as the requested continuum construction.

## 2. Provenance and write boundary

* Destination: `ACACIA0047/ising-model-cache`, branch `main`, this research unit only.
* Starting main commit: `cc607915133250b682262c5385a8052277f363cc`.
* Frozen predecessor: `ACACIA0047/ising-model` at `ad44e35149b82033b1705c47aabe30227b469c73`, read only. The local navigation is a guide to sources, not an assumption that all indexed claims are established.
* YM inspiration: RP1 at `ethanwsussman/Yang--Mills-LLM-experiment`, commit `af96f9c5ec6d05a5c8f251256d87970d73b7f25a`. Its unvetted general rotation theorem is not used as a black box.
* Other research units, root instructions, and frozen inputs are not modified. Publications preserve any concurrent main-branch work using the current tree and an expected-head update.

## 3. Results for the original model

| Result | Exact scope | Evidence |
|---|---|---|
| Exact dimer conditional Ising law, couplings (beta,2 beta,2 beta) after staggering | Every finite retained record; explicit induced active set and fields | [CF2--CF4](../work/conditional-fluctuation.md) |
| No uniform exponential mixing bound over all conditional records and boxes at beta_c | Finite all-zero records have positive probability; conditional susceptibility dominates critical Ising | [CF8--CF12](../work/conditional-fluctuation.md) |
| Averaged conditional variance and fixed-order moment control | Actual infinite free critical state and its full retained-record sigma-algebra | [CF13--CF16](../work/conditional-fluctuation.md) |
| Averaged absolute conditional susceptibility bounded | Compatible finite periodic tori; no unproved infinite-posterior passage | [CF17](../work/conditional-fluctuation.md) |
| Smooth block replacement error O(ell^2 a^{1/2-Delta}) in every fixed L^r | Original model, any candidate Delta in the target interval; ell comparable to a^{1/3} is admissible | [CF18--CF25](../work/conditional-fluctuation.md) |
| Arbitrary-source domination by homogeneous magnetic pressure | Every finite real lattice source in the prescribed infinite free state; Schwartz sources by truncation | [SG1 and Section 2](../work/source-growth.md) |
| Pressure-inverse normalization gives tightness and mixed-moment subsequential convergence | b_a=P^{-1}(a^3), allowing the zero law and multiple tangents | [SG5--SG6, SG19--SG21](../work/source-growth.md) |
| Continuous stationarity, cubic and spin-flip symmetry, coordinate/diagonal affine RP | Every pressure-normalized tangent law | [PT6--PT20](../work/pressure-tangent.md) |
| Full-law moment determinacy and complete polynomial OS spectral wedges H_i>=|P_j| | Every pressure-normalized tangent, all polynomial degrees; no round-cone substitution | [PT21--PT29](../work/pressure-tangent.md) |
| Finite plus-box pressure comparison | P(h)<=h m_R^+(0)+(h^2/2)chi_R | [SG27--SG28](../work/source-growth.md) |
| Scalar block-sum entropy controls the actual plus-boundary mean and pressure budget | Exact inequalities BP4 and BP15; only a surface-order entropy bound is currently established | [Boundary pressure](../work/boundary-pressure.md) |
| Conditional locality equals a uniform residual-spectrum modulus | Exact finite-torus equivalence; linear retained observables miss the relevant predictor | [CL8, CL14--CL20](../work/conditional-locality.md) |

The three central formulas are

\[
\mathbb E\operatorname{Var}\!\left(\sum_z t_zp_z\mid q\right)
 \le(4\beta_c)^{-1}\sum_z t_z^2,
\tag{S1}
\]

\[
\log\mathbb E e^{\sum_x h_x\sigma_x}\le\sum_xP(|h_x|),
\qquad b_a=P^{-1}(a^3),
\tag{S2}
\]

\[
\log\mathbb E e^{t\Phi(f)}\le|t|\|f\|_1+t^2\|f\|_2^2,
\qquad H_i\ge|P_j|\quad(j\ne i).
\tag{S3}
\]

(S1) is an averaged statement; it does not contradict the worst-record obstruction. (S2)--(S3) do not establish nondegeneracy or a fixed pure-power normalization.

## 4. Conditional deductions that reduce specific obligations

### 4.1 Pressure power plus a same-normalization variance witness

If the original magnetic pressure obeys P(h)<=C h^p near zero, with 1<p<2, then b_a=c a^{3/p} yields uniform subquadratic Laplace growth, tightness, and all fixed mixed-moment subsequential convergence. If some smear has a positive variance liminf at this **same** normalization, every tangent has a non-Gaussian marginal. The target range is 6/5<p<3/2. Neither input has been proved here for any such p.

For a nonnegative compact smear X with variance v and log E exp(tX)<=K|t|^p, the Lee--Yang product yields the quantitative bound

\[
-\kappa_4(X)\ge
\frac{12(2-p)}{4-p}\,v
\left(\frac{v}{K(4-p)}\right)^{2/(2-p)}.
\tag{S4}
\]

A uniform positive variance and bounded K therefore give a strictly negative fourth cumulant in every tangent. The derivation uses only the bounded fixed-mesh Lee--Yang product, so no zero-product/continuum-limit exchange is needed. See [pressure-scaling.md, Sections 2.1--2.3](../work/pressure-scaling.md).

### 4.2 All-order rotations with smaller spectral premises

[reflection-route.md](../work/reflection-route.md) proves the needed two-mirror spectral lemma directly. For a supplied regular Ising-type moment hierarchy with the explicitly listed radial covariance, contact, and point-insertion inputs, the frozen cutoff proof can run in one coordinate plane at a time. It needs H_i>=|P_j|; the previously stated full round-cone premise can be removed.

The chain estimate yields complex-angle growth O((1+|b|)exp(3|b|)), independent of the moment order. Cubic quarter-turn symmetry puts the first possible nonconstant angular frequency at 4; the growth bound kills all such modes. Reconstruction then settles the **fixed** Gaussian-mollifier angular obstruction in this supplied-hierarchy setting. The original mollifier is never changed with the angular variable.

The predecessor already contained a conditional rotation theorem with a stronger spectral premise. The advance is the explicit planar reduction and direct mirror proof, not a claim that every prior analytic obstacle was previously untouched.

The subsequent [pressure-rotation-bridge.md](../work/pressure-rotation-bridge.md) now pays the actual-to-regular bridge **with its named frozen proof dependencies adopted**. For one fixed nonnegative bump psi, put v_a=Var Phi_a(psi), and let X_a be the same lattice field normalized to Var X_a(psi)=1. Then Phi_a=sqrt(v_a)X_a exactly. The one-bump comparison proves that v_a tending to zero makes the whole tangent zero. If v_a tends to v>0, the same mesh sequence gives the actual unit-variance tangent X=Phi/sqrt(v), with every mixed moment converging.

The frozen actual-model covariance theorem, finite-mirror regularity theorem, contact theorem and chain-insertion theorem apply with their exact hypotheses as listed in the bridge's Section 8. They supply radial covariance c delta_0+C_0, separated analyticity, Gaussian collision contacts, and the canonical point insertion. Together with the new planar cutoff argument, this gives **O(3) invariance of every pressure-normalized tangent law and its full moment hierarchy**. The source bound also gives c<=2 for its contact intensity. No additional unproved model estimate is inserted in this bridge; the nontrivial frozen mathematical claims are explicit adopted inputs, and their full predecessor chains were not independently re-certified in this exploration.

This advances the rotation component at the scope of actual pressure tangents. The zero law is still permitted, and neither pure-power normalization nor full-sequence convergence is supplied.

### 4.3 Normalization drift

For pressure normalization,

\[
\Delta_{\rm eff}(a)=3-\frac{3P(b_a)}{b_aP'(b_a)},\qquad
\frac{d}{d\log a}\log\frac{b_a}{a^{3-\Delta}}
 =\Delta-\Delta_{\rm eff}(a).
\tag{S5}
\]

A convergent logarithmic primitive can pay the fixed-amplitude requirement. A limiting effective exponent alone cannot remove a slowly varying factor. Elementary convexity/GHS bounds only give 0<=Delta_eff<=3/2. See [pressure-scaling.md, Sections 3--4](../work/pressure-scaling.md).

### 4.4 Two scalar inputs suffice for a nonzero, non-Gaussian subsequential package

Let d_R be the relative entropy between the laws of S_(B_R) under plus boundary on B_(2R) and under the infinite free state. With Q_R=R^3 b^2 chi_R and r=floor(R/3), the exact entropy bridge is

\[
R^3P(b)\le C\sqrt{d_rQ_R}+\tfrac12Q_R.
\tag{S6}
\]

For pressure normalization, the left side stays bounded below when R=floor(1/a). Hence **a uniform bound on d_R would force nonzero pressure tangents**, by an explicit positive lower bound for Q_R and the bump variance. If pressure tangents collapse, this same inequality forces d_r to diverge along that sequence. See [PE4--PE8](../work/pressure-entropy-criterion.md).

More generally, the two unproved scalar hypotheses

\[
\sup_Rd_R<\infty,\qquad
A_-h^p\le P(h)\le A_+h^p\quad(h\downarrow0),
\quad \tfrac65<p<\tfrac32,
\tag{S7}
\]

would imply tightness, same-normalization nondegeneracy, all mixed-moment subsequential convergence, and a strictly negative compact-smear fourth cumulant at the original pure-power normalization b_a=c a^{3/p}. No separate variance exponent is assumed in this implication. With the named frozen symmetry inputs adopted, those tangents also have the rotational and regular-hierarchy conclusions above. **Uniqueness, clustering, exact two-point power and special conformal covariance remain open even under (S7).** The full derivation is [pressure-entropy-criterion.md](../work/pressure-entropy-criterion.md).

## 5. What the Bałaban analogy actually changed

The analogy led to an exact eliminated-variable model, a test of uniform fiber estimates, and a distinction between averaged control and inductive effective-density closure. It also prompted an explicit normalization drift rather than treating a field-strength factor as already constant. The detailed explanation and primary references are in [balaban-transfer.md](../work/balaban-transfer.md).

The concrete result is that **uniformly massive fibers are unavailable for this dimer map, while averaged fluctuations and shrinking-mesoscopic replacement are available**. No controlled iterative critical RG trajectory or non-Gaussian fixed point has been constructed.

## 6. Remaining targets and immediate continuation

1. **Averaged locality.** Prove the explicit uniform Fourier modulus CL16/CL20 for the actual nonlinear conditional predictor. The new covariance-data examples meet all used two-point bounds yet have escaping mass; they show the need for additional record information, not a counterexample to actual Ising locality. Then control higher connected responses and stability after another integration.
2. **Boundary payment.** Bound the precisely defined scalar entropy d_R, or a weaker estimate useful in (S6). The actual direct bound is O(R^2), not O(1). GHS only bounds centered plus-state fluctuations; it does not bound the boundary-induced mean. The fixed-field screening estimate BP23, adopting the frozen same-graph backbone lemma, supplies another actual interface but still needs a quantitative magnetic modulus.
3. **Normalization and contact.** The actual-to-regular rotation bridge is now paid within the named frozen proof chain. The next model targets are nondegeneracy and the pressure asymptotics, with elimination of any surviving contact contribution when proving the original two-point requirement.
4. **Original normalization and uniqueness.** Obtain nondegeneracy, a dimension in (1/2,1), a constant pure-power amplitude, and full-sequence convergence.
5. **Complete the target axioms.** Establish the remaining OS/clustering, separated smoothness, exact two-point normalization, and special conformal requirements for that same limit.

The work above consists of exploratory calculations, not independent audits. The new scalar entropy and pressure criteria specify remaining original-model estimates; they do not discharge them. The complete proof obligations in items 4--5 remain open. Written proof steps and narrowly selected primary sources are the validation in this batch; no numerical simulation or software test could certify these theorem claims.
