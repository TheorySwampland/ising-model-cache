# Research status — Phase 2, session 2

Updated: 2026-10-26 (America/Los_Angeles). Task type: exploration. Lead: Lacia. The complete unit [ENTRY.md](../ENTRY.md) was read before research and on continuation. This record reports written derivations; it does not claim independent review, Lean verification, or literature novelty.

Continuation checkpoint: this batch starts from published main 669f471ef4ad4ad8e336b5ae7449b3077b67608b, which includes the preceding entropy/pressure batch 7bc16c046748f691326f8229c60e1f79da1d8721 and the strict endpoint deduction. It weakens the noncollapse input to a standardized boundary mean or noisy overlap, derives an exact annular entropy channel, obtains an actual sparse-exception cluster approximation, and gives a three-scalar-limit criterion for exact covariance and pressure regular variation. The new uniform mean and scalar convergence inputs are not proved. The original proposition remains open.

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
* A concurrent session-1 retained-response result at 4c5e2dde76579b79e0cc926dbc13b7c40d3bd166 is used read only in annular-screening.md, Section 7. Its deterministic variance ceiling and actual conditional predictor are explicit inputs to that short cross-route corollary.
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
| Scalar block-sum entropy controls the actual plus-boundary mean and pressure budget | Exact inequalities BP4 and BP15; subsequent shell/GHS argument improves its actual upper bound to o(R^2) | [Boundary pressure](../work/boundary-pressure.md), [ER4--ER6](../work/boundary-entropy-response.md) |
| Conditional locality equals a uniform residual-spectrum modulus | Exact finite-torus equivalence; linear retained observables miss the relevant predictor | [CL8, CL14--CL20](../work/conditional-locality.md) |
| Conditional locality equals root-cluster uniform integrability in an exact replica FK mixture | Actual finite-torus identity and equivalence; Gaussian occupancy bound does not yet prove the required uniform integrability | [CP7--CP22](../work/conditional-paths.md) |
| Exponential moment for the cluster intersection-square sum and sparse exceptional occupancy | Actual replica/FK tori and their local-limit augmentation; preserves the original free-state spin marginal | [Residual integrability](../work/residual-integrability.md) |
| Sparse-exception modification at pressure scale with error and physical short-cluster diameter O(a^(1/8)) | A coupled approximation of the actual field; conditional color locality does not imply locality after averaging the geometry | [Residual integrability](../work/residual-integrability.md) |
| Averaged replica residual fails Ising Wick and Lee--Yang structure | Actual one-site fourth cumulant is strictly positive, with explicit off-imaginary mgf zeros | [CP33--CP37](../work/conditional-paths.md) |
| Exact annular KL contraction and nested-shell entropy product | All finite outer-record laws; contraction depends on the actual unknown annular free energy F_R | [AS5--AS20](../work/annular-screening.md) |
| Gaussian-observed entropy/overlap and ordinary wired-mass criterion | Exact equivalences with the standardized plus-block mean; no uniform bound is inferred | [SB8--SB24](../work/scalar-boundary-entropy.md) |
| Full-law mixing, all-moment OS clustering, unique OS vacuum | Every pressure tangent, adopting the already named frozen covariance tail; association transfer and nonlinear covariance bound proved directly | [AC3--AC16](../work/association-clustering.md) |
| Corrected OS II linear-growth bound on arbitrary multi-variable Schwartz tests | Every pressure tangent; positive moment measures and the Ising pairing bound give a direct weighted-measure proof | [EP4--EP7](../work/pressure-endpoint.md) |
| Selected pressure tangent has a subquadratic source envelope and no contacts | Actual critical magnetic lower bound plus record-scale selection; the selected tangent may be zero | [RS3--RS12, RS19--RS20](../work/pressure-record-selection.md) |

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

The second-batch [association-clustering.md](../work/association-clustering.md) additionally pays clustering at this same scope. FKG passes to vectors of nonnegative smeared fields. For associated vectors X,Y, the explicit four-monotone-functions argument gives |Cov(F(X),G(Y))| bounded by the sum of cross covariances times coordinate Lipschitz constants. The adopted C_0(r)<=A/r outer bound makes these cross covariances tend to zero. Density and stationarity then extend this to every pair of L2 observables, proving strong mixing of the full field law. All polynomial moments cluster, and the OS semigroup converges to the one-dimensional vacuum projection. This establishes a unique vacuum, with no claim of a positive gap. No entropy or pressure-power premise is used for this implication.

The endpoint continuation also supplies the corrected OS II linear-growth axiom on **arbitrary multi-variable Schwartz tests**. For w(x)=(1+|x|^2)^(-N/2), N>3, the source bound gives a finite weighted covariance J. Positivity and the full-measure Ising pairing bound then give |S_n(F)|<=e^(J/2) n! |F|_(Nn). This closes the reconstruction regularity obligation at the same tangent-level scope; it is stronger than separate temperedness or a bound on product smears. The exact norm and external OS II theorem are recorded in [pressure-endpoint.md, Section 2](../work/pressure-endpoint.md).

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

would imply tightness, same-normalization nondegeneracy, all mixed-moment subsequential convergence, and a strictly negative compact-smear fourth cumulant at the original pure-power normalization b_a=c a^{3/p}. No separate variance exponent is assumed in this implication. With the named frozen symmetry inputs adopted, those tangents also have the rotational and regular-hierarchy conclusions above; the new association argument supplies clustering and the unique OS vacuum. **Uniqueness of the tangent, exact two-point power and special conformal covariance remain open even under (S7).** The full derivation is [pressure-entropy-criterion.md](../work/pressure-entropy-criterion.md), with the further consequences in [pressure-covariance.md](../work/pressure-covariance.md).

The present continuation weakens the entropy premise in this entire noncollapse argument to bounded standardized plus-block mean, as explained in Section 4.9. Bounded hard scalar entropy remains sufficient, but is no longer the preferred missing input.

### 4.5 Selected non-Gaussian tangents need no pressure regular-variation hypothesis

The actual critical mean-field lower bound M(h)>=c h^(1/3) supplies P(h)>=c' h^(4/3). For p>4/3, P(h)/h^p tends to infinity as h goes to zero. Choosing record maxima of this ratio gives scales h_n with P(sh_n)/P(h_n)<=s^p for s>=1 in the relevant small-field interval. A diagonal choice p_n decreasing to 4/3, combined with a_n=P(h_n)^(1/3), yields an actual pressure tangent obeying

\[
\log\mathbb E e^{t\Phi(f)}
 \le |t|\|f\|_1+|t|^{4/3}\|f\|_{4/3}^{4/3}.
\tag{S8}
\]

This selected tangent is allowed to be zero. It has no contact covariance, by applying (S8) to L2-normalized shrinking tests. If bounded scalar entropy is supplied, PE-A makes its fixed bump variance positive; then (S8) gives non-Gaussianity and an explicit strictly negative fourth cumulant. With the named frozen contact/hierarchy results adopted, the non-Gaussian contribution lies in separated regular four-point correlations. Thus **bounded scalar entropy alone suffices for some nonzero non-Gaussian pressure tangent**, using an actual classical lower magnetic bound instead of an additional regular-variation assumption. It still does not supply a fixed power normalizer, a scaling dimension or full-sequence convergence. See [pressure-record-selection.md](../work/pressure-record-selection.md).

### 4.6 Pressure powers also pay contact removal and concrete spectral estimates

Under the upper pressure power P(h)<=C h^p alone, with alpha=6/p-3, the original lattice susceptibility satisfies chi_R<=C R^alpha. At b_a=c a^(3/p), every fixed-order collision tube in a compact physical set has moment mass at most C(epsilon+a)^alpha. Consequently all contact terms disappear before passing to a tangent; this does not need the frozen Gaussian contact theorem.

Under both scalar hypotheses (S7), the lattice susceptibility is comparable to R^alpha. Exact prelimit dilation plus same-mesh nondegeneracy gives, using the adopted radial covariance theorem,

\[
c r^{-2\Delta}\le C_0(r)\le C r^{-2\Delta}
\qquad(r>0),\qquad \Delta=3-3/p.
\tag{S9}
\]

This is power comparability, not exact scale covariance. For Delta>1/2 the temporal chain row becomes summable; the heat-sandwiched point insertion is bounded with ||A_t||<=C t^(-Delta), and its double finite-energy cutoff has norm O(E^Delta). With the two-sided covariance bound, a nonzero one-field OS vector has low-energy spectral mass comparable to epsilon^(2Delta), excluding a positive gap in that sector. All these lower bounds retain the pressure/entropy premises; the operator upper bound only needs the upper pressure power and the adopted hierarchy. See [pressure-covariance.md](../work/pressure-covariance.md).

### 4.7 Boundary interaction and the actual replica law specify the next geometric inputs

For U=partial_ext B_R and T=partial_ext B_(2R), shell data processing and sequential positive pinning give the actual bound

\[
d_R\le D_R\le\mathcal I(U,T)
\le6(2R+1)^2m_{R-1}^+=o(R^2),
\quad
\mathcal I(U,T)=\log\frac{\mu(E_U E_T)}{\mu(E_U)\mu(E_T)}.
\tag{S10}
\]

The interaction equals the double integral of Cov_(uU+vT)(S_U,S_T) over nonnegative pinning fields, with explicit controlled tails. A different exact sufficient condition for bounded entropy is a uniform positive probability of **physical** nonconnection between U and T in the specified plus/plus annular FK law. The law, event, and opposite/same boundary partition-function ratio are written out in [boundary-entropy-response.md](../work/boundary-entropy-response.md). Neither uniform integrated response nor uniform nonconnection is proved.

For the dimer branch, conditional duplication cancels the mixed-sign fields from the disagreement spins. The averaged absolute conditional covariance is twice the connection probability in an explicitly normalized mixture of zero-field FK measures with doubled conditional couplings. Its mixture weight contains an inverse conditional partition function. CF26 is equivalent to uniform integrability of the rooted cluster size X_L; only E X_L<=1/(8 beta) is currently known. The new largest-cluster occupancy bound is 2 exp(-2 beta m^2/|B|), which allows sparse long clusters and does not pay uniform integrability. The one-site disagreement field has positive fourth cumulant and off-axis mgf zeros, so the original Ising Wick/Lee--Yang structure is unavailable as an automatic next-step effective-measure class. See [conditional-paths.md](../work/conditional-paths.md).

### 4.8 A nonzero global Lp pressure tangent must be strictly above the canonical endpoint

Suppose an actual tangent has, for all real t and Schwartz f,

\[
\log\mathbb E e^{t\Phi(f)}\le K|t|^p\|f\|_p^p,
\qquad 1<p<2.
\tag{S11}
\]

With the named frozen covariance, mass-representation and rotation conclusions adopted, the new [pressure-endpoint.md](../work/pressure-endpoint.md) proves

\[
\Phi\ne0\quad\Longrightarrow\quad p>6/5,
\qquad \Delta=3-3/p>1/2.
\tag{S12}
\]

For p<6/5 the covariance bound at small radii contradicts any nonzero positive radial mass mixture. At p=6/5, contact removal and C_0(r)<=A/r imply a finite positive total spectral mass M. The canonical ultraviolet dilations R^(-5/2) Phi(f(./R)) retain (S11) with the same constant and have a subsequential covariance limit M/(4 pi |x|). Association proves clustering again for this ultraviolet limit; the corrected OS growth estimate above pays the full reconstruction hypothesis. The standard massless Jost--Schroer--Pohlmeyer theorem forces the reconstructed field to be free. Uniform positive Wick domination excludes equal-time and contact contributions, so the entire Euclidean law is Gaussian. Its quadratic log moment-generating function contradicts the global |t|^(6/5) bound.

This implication does not assume bounded scalar entropy, a lower pressure power, exact scale invariance or a mass gap. It does depend on the explicitly imported frozen actual-tangent proofs and the standard published reconstruction/rigidity theorems; no independent re-certification of those inputs is claimed. No quantitative gap above 6/5 follows.

If the upper pressure hypothesis P(h)<=C h^p holds with 1<p<=6/5, tightness and the absence of any nonzero tangent imply convergence to zero along **all** real meshes at b_a=c a^(3/p), with every fixed mixed moment tending to zero. This is a conditional zero-limit result at that normalization, not a negation of the original proposition's possible normalization with Delta>1/2. In the nonzero two-sided-pressure/entropy package, the strict lower bound on p is now a consequence rather than an additional independent restriction.

### 4.9 Scalar overlap and a typical wired-mass event suffice for noncollapse

Put V_R=Var_mu(S_(B_R)) and

\[
u_R=\frac{E_{B_{2R},+}S_{B_R}}{\sqrt{V_R}}.
\tag{S13}
\]

Actual GHS and domain comparison give Var_+(S_(B_R))<=V_R. The direct pressure bridge is

\[
L^3P(b)\le C u_{\lfloor L/3\rfloor}\sqrt{Q_L(b)}
                  +\tfrac12Q_L(b).
\tag{S14}
\]

Thus sup_R u_R<infinity suffices for nonzero pressure tangents and, together with the actual record-scale construction, a selected nonzero non-Gaussian tangent. This is weaker than controlling the hard scalar entropy d_R, which implies u_R^2<=2d_R.

Add independent Gaussian observation noise of variance exactly V_R to each block-sum law, without changing the target field. If tilde d_R and tilde o_R denote the resulting relative entropy and overlap, then

\[
\frac{u_R^2}{4}\le\widetilde d_R\le1+\frac{u_R^2}{2},
\qquad
2\Phi_{\rm G}\!\left(-\frac{\sqrt{u_R^2+2}}2\right)
\le\widetilde o_R\le
\min\!\left(1,\frac{16}{u_R^2+8}\right).
\tag{S15}
\]

Consequently bounded u_R, bounded observed entropy and uniformly positive observed overlap are equivalent. Positive overlap of the unsmoothed scalar laws is already sufficient. No atomwise comparison or log-concavity of the magnetization distribution is assumed.

There is also an ordinary outer-wired FK formulation, without an additionally pinned inner shell. Let W_R count vertices in B_R connected to the fixed-plus exterior of B_(2R). Exact conditional coloring gives E W_R=E_+S_(B_R) and Var W_R<=V_R. A scale-uniform event

\[
\Pr\{W_R\le K\sqrt{V_R}\}\ge\epsilon>0
\tag{S16}
\]

therefore implies u_R<=K+sqrt((1-epsilon)/epsilon). Conversely bounded u_R gives such a lower quantile. The event permits boundary clusters to enter the observation block while restricting their aggregate mass at the fluctuation scale. It is a weaker geometric target than complete annular nonconnection.

The same note proves that the orientation part of hard scalar entropy costs at most log 2; any divergence is in the distribution of |S|. It also gives an exact projected Fisher-score route to (S13). Under bounded u_R, the actual infrared bound and the explicitly adopted endpoint theorem further imply chi_R=o(R^2), m_R^+=o(R^(-1/2)), P(h)=o(h^(6/5)), M(h)=o(h^(1/5)), and b_a/a^(5/2)->infinity. No positive exponent gap is derived. All uniform hypotheses remain unpaid; see [scalar-boundary-entropy.md](../work/scalar-boundary-entropy.md).

### 4.10 Annular free energy controls an entire inward entropy channel

Let F_R=log(Z_(++)/Z_(-+))=-log epsilon_R for the exact annulus already defined, with epsilon_R its physical nonconnection probability. For the actual conditional channel Pi_R from outer-shell records to inner-shell records, ferromagnetic log-supermodularity gives a common component of weight e^(-2F_R). Thus for arbitrary outer-record laws alpha,beta,

\[
D(\alpha\Pi_R\|\beta\Pi_R)
\le(1-e^{-2F_R})D(\alpha\|\beta).
\tag{S17}
\]

This retains the full interior partition weight and applies to mixed-sign records without using GHS at mixed fields. On nested dyadic shells, the deep-interior entropy is at most the single top-shell cost F_top times the product of these contraction factors. A uniform finite F_R would yield polynomial full-configuration entropy screening in the ratio of radii.

The same physical annular probability gives m_(2R)^+<=(1-epsilon_R)m_R^+. Combined with the classical critical lower bound m_R^+>=c/R, an eventual uniform F_R<C<log2 is impossible. Thus critical annular interaction cannot be treated as arbitrarily weak. No uniform finite F_R has been proved, and large-radius-ratio screening alone does not pay the comparable-radius noncollapse input. See [annular-screening.md](../work/annular-screening.md).

A read-only combination with session 1's retained-response budget gives two further exact implications. For a genuinely separating retained grid, the plus-boundary source mean equals the mean of its true nonlinear conditional predictor, with no mean-replacement error. The outward annular channel also contracts chi-square; when the discarded conditional variance is measurable inside the first shell, the complete Brownian observation response budget gains the spatial factor product_j(1-e^(-2F_j)). No scale-uniform factor or signal-relative response estimate is thereby obtained. The pinned source, hypotheses and formulas are in AS23--AS30.

### 4.11 A sparse-exception approximation from the actual replica geometry

In the exact replica/FK augmentation, let

\[
\mathcal V_B=\sum_C|C\cap B|^2.
\]

Conditional fair coloring and Gaussian integration upgrade the source bound to

\[
E\exp\!\left(\frac{\beta_c\mathcal V_B}{|B|}\right)
\le\sqrt2.
\tag{S18}
\]

Let E_n be the vertices belonging to clusters larger than n. Connectedness gives |E_n cap B|<=mathcal V_(B^(+n))/(n+1). Consequently for boxes of side R>=n and every fixed moment order r, the exceptional occupancy has Lr norm at most C_r |B|/(n+1). Unlike a first-moment density estimate, this controls arbitrary bounded modifications on those vertices in every fixed field moment.

At pressure normalization the actual lower bound P(h)>=c h^(4/3) gives b_a<=C a^(9/4). Choosing n=floor(a^(-7/8)) therefore makes both the physical diameter of a retained small color cluster and the Lr error of arbitrary uniformly bounded fine-spin modifications on exceptional dimers O(a^(1/8)), for every fixed Schwartz test. The local-limit construction keeps the original infinite free spin law as a marginal; it does not assert that two limiting replicas are conditionally independent given the entire infinite retained record.

Conditioned on the geometry, the small colors have an explicit finite-range log-cosh source action and controlled higher source responses. The actual finite posterior kernel also has finite-range approximations with uniform ell^p error at most (4 beta_c)^(-1)(n+1)^(-(1-1/p)) for every p>1. The ell^1 endpoint is still the unpaid rooted-cluster uniform integrability.

Averaging the random geometry can reintroduce distant higher correlations: the fourth cumulant has the exact decomposition -2 E sum_C a_C^4 + 3 Var(sum_C a_C^2). Color deletion by itself does not construct an iterated effective-measure class. See [residual-integrability.md](../work/residual-integrability.md).

### 4.12 Three full-mesh Gaussian variance limits determine exact covariance

Let psi(x)=exp(-|x|^2/2), psi_R(x)=psi(x/R), and v_a(R)=Var Phi_a(psi_R) at pressure normalization. Suppose only the three scalar quantities v_a(1), v_a(2), v_a(3) converge along **all real meshes**, with the first limit positive. These convergence assertions are new unpaid inputs, not consequences of subsequence compactness.

The exact lattice dilation identity determines the limits of b_a/b_(a/2) and b_a/b_(a/3). Their multiplicative cocycle and monotonicity extend the ratios from the dense group generated by 2 and 3 to every radius. Hence b_a is regularly varying with index q and P with index p=3/q. The actual magnetic lower bound gives p<=4/3. The adopted radial covariance and strict endpoint theorem force p>6/5.

Moreover every tangent has Var Phi(psi_R)=v_1 R^(2q). Gaussian autocorrelation makes this a Laplace transform of the radial covariance measure. Uniqueness of that transform identifies the entire covariance, including the absence of a contact atom:

\[
C_0(r)=A_\Delta r^{-2\Delta},\qquad
\frac12<\Delta=3-\frac3p\le\frac34,\qquad
A_\Delta=\frac{v_1}
 {2^{4-2\Delta}\pi^{5/2}\Gamma(3/2-\Delta)}.
\tag{S19}
\]

Thus these three scalar limits imply full-mesh convergence of all second moments, and every tangent is nonzero and non-Gaussian with the exact same two-point function. They do not imply uniqueness of higher moments. Dilation acts on the tangent set and becomes a symmetry of the full law only if that remaining uniqueness is supplied.

The normalizer still has the form b_a=a^q L(a), with L slowly varying. A fixed finite positive pure-power amplitude is equivalent here to L(a) tending to a finite positive limit; variance alone detects the failure if L tends to zero, infinity or distinct positive values. The amplitude primitive and special conformal covariance remain open. See [pressure-dilation.md](../work/pressure-dilation.md).

## 5. What the Bałaban analogy actually changed

The analogy led to an exact eliminated-variable model, a test of uniform fiber estimates, and a distinction between averaged control and inductive effective-density closure. It also prompted an explicit normalization drift rather than treating a field-strength factor as already constant. The detailed explanation and primary references are in [balaban-transfer.md](../work/balaban-transfer.md).

The concrete result is that **uniformly massive fibers are unavailable for this dimer map, while averaged fluctuations, shrinking-mesoscopic replacement and a quantitative sparse-exception approximation are available**. The present cluster decomposition gives a finite-range conditional color action outside a controlled exceptional set. Correlations of its random geometry and the class of the next effective density remain unclosed. No controlled iterative critical RG trajectory or non-Gaussian fixed point has been constructed.

## 6. Remaining targets and immediate continuation

1. **Boundary payment.** Prove bounded u_R, or the equivalent positive observed overlap or ordinary wired-mass lower quantile (S16). This is the preferred sufficient input for noncollapse; the stronger hard entropy and worst-record annular criteria need not be imposed. The projected scalar response preserves information which a full boundary-variance estimate discards. None of these uniform estimates is proved.
2. **Averaged locality.** Prove rooted disagreement-cluster uniform integrability CP14, equivalently the uniform Fourier modulus CL16/CL20, or derive a sufficient iterated response estimate from the new sparse-exception decomposition. Finite-range conditional colors do not control the correlations of the random geometry. Higher connected responses after its integration and a second-step effective class remain open.
3. **Covariance and normalization.** Establish the three full-mesh Gaussian variance limits in Section 4.12, or another actual-model mechanism giving pressure regular variation and exact covariance. The new finite-observable criterion separates this task from full higher-moment uniqueness. Remove the remaining slowly varying amplitude by paying the logarithmic primitive.
4. **Original normalization and uniqueness.** Obtain nondegeneracy, the required fixed pure-power amplitude and full-sequence higher-moment convergence at that normalization. A unique covariance under a conditional criterion does not identify the non-Gaussian law.
5. **Complete the original conjunction.** Transfer the established tangent-level OS and regularity package to the required unique nonzero fixed-power limit, establish its exact two-point normalization, and prove special conformal covariance.

The work above consists of exploratory calculations, not independent audits. The new scalar entropy and pressure criteria specify remaining original-model estimates; they do not discharge them. The complete proof obligations in items 4--5 remain open. Written proof steps and narrowly selected primary sources are the validation in this batch; no numerical simulation or software test could certify these theorem claims.
