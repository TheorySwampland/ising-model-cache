# Finite-scale gates: critical tuning, local pinned budgets, and two-terminal transport

Date: 2026-10-28 (America/Los_Angeles). Session 10 exploratory derivation.
Repository baseline: `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
The root `AGENTS.md`, session-10 `ENTRY.md`, direction document, and the session-2 scalar-boundary and conditional-nonlinearity notes were read in full. Other units are read-only. This note contains elementary deductions, not an independent audit, a novelty claim, or a solution of the full 3D Ising scaling-limit problem.

**2026-10-29 continuation correction.** The first batch missed the
later Phase-1 source
[exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md).
Its Theorem 1 proves the general full-defect one-leg inequality (FG20),
including arbitrary odd occurrence lists, and Section 7 passes it to
the prescribed critical free state. That complete author derivation
was read during this continuation and is now an inherited input.
The unsuccessful switching attempt in Section 5 is retained as history,
not as a current obstruction to the inequality. The new application and
its scale limitation are in [collective-transport.md](collective-transport.md).

**Fifth-batch continuation.**
[physical-defect-anchors.md](physical-defect-anchors.md) now proves
`B>51/500` for an eight-spin source in the original critical state,
using a continuous parameter enclosure and a finite 32-site collar.
[replica-scale-gate.md](replica-scale-gate.md) supplies the finite-cell
three-replica gate and its exact microscopic execution.
[nonlinear-scale-transfer.md](nonlinear-scale-transfer.md) records
constructive interface gains and quantitative variance/clock losses.
These provide a physical base and concrete propagation interfaces;
they do not remove the all-scale and exact-criticality requirements
explained below.

## 1. Outcome and reason for the finite-scale target choice

Three rigorous deductions constrain the proposed finite-certificate programme.

1. A finite list of strict conditions on local free-state moments cannot by itself imply anomalous-power noncollapse. Such conditions persist to some subcritical inverse temperatures, where that normalization collapses. A valid induction must use exact criticality, a non-open global condition, or additional hypotheses that exclude those subcritical states.
2. The positive pinned third-cumulant budget carried entirely by neighborhoods of radius `L` is at most twice the full source variance times the largest variance of a source restricted to one such neighborhood. Consequently, all fixed-support translated pinned certificates, and quantitatively many growing-support certificates, account for a vanishing continuum budget. At pressure normalization, using the existing variance and pressure inputs, this includes `L=o(R^(9/10))`.
3. The complete four-point defect transports exactly and positively through arbitrary components attached by at most two boundary spins. This includes components with cycles. A three-terminal conditional expansion introduces cubic boundary terms, so this particular linear representation does not extend directly. The general one-leg full-defect inequality is available from the Phase-1 source identified above.

These results do not prohibit an open finite-window induction for the standardized plus-boundary mean `u_R`. Bounded `u_R` is compatible with subcritical behavior; exact critical pressure information can be invoked after that bound. They do prohibit treating a finite positive local pinned budget as a self-sustaining continuum non-Gaussian certificate without a new cross-scale mechanism.

**Concurrent localization result.** During synchronization at
`05897c0494ea356df13b8359859bce37649d4ac5`, session 3's
[source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md)
was consulted. Its SS7 and SS15--SS23 give stronger geometric removal
of every near pair for actual variance-normalized fixed compact diffuse
profiles; SS29 excludes partial-diagonal limiting mass. Since the
positive pinned kernel here is at most the full fourth-deficit kernel,
those estimates also apply to its restricted subbudgets. Section 3
below remains useful as a direct arbitrary-source inequality and for its
explicit pressure/Schwartz and supplied-power consequences. It is not
the sole or strongest available spatial separation statement.

## 2. A finite strict-certificate obstruction

Let `mu_beta^f` be the zero-field infinite-volume free state of the specified nearest-neighbor ferromagnetic model. For a finite set `A`, write

\[
m_A(\beta)=\mu_\beta^{\mathrm f}(\sigma_A).
\]

### Lemma 2.1: left continuity of every finite marginal

For every finite `A`,

\[
\lim_{\beta\uparrow\beta_0}m_A(\beta)=m_A(\beta_0),\qquad \beta_0>0.
\tag{FG1}
\]

Odd moments vanish by spin flip. For even moments, finite-volume GKS and free-volume exhaustion give

\[
m_A(\beta)=\sup_{\Lambda\supset A}
\langle\sigma_A\rangle_{\Lambda,\beta}^{\mathrm f}.
\]

The finite-volume functions are increasing and continuous in beta. If `beta_n` increases to `beta_0`, then

\[
\sup_n m_A(\beta_n)
=\sup_n\sup_\Lambda m_{A,\Lambda}(\beta_n)
=\sup_\Lambda\sup_n m_{A,\Lambda}(\beta_n)
=\sup_\Lambda m_{A,\Lambda}(\beta_0).
\]

This proves (FG1). Since a cylinder probability is a finite Walsh-linear combination of the `m_A`, every finite marginal is left-continuous. This proof does not need a critical magnetization-continuity theorem.

### Proposition 2.2: no open finite local certificate of anomalous noncollapse

Let `z(beta)` be a finite vector of free-state cylinder moments, together with any finitely many fixed-volume Ising expectations and beta itself. Let `F_1,...,F_m` be continuous functions of this vector. Suppose

\[
F_j(z(\beta_c))>0\qquad(1\le j\le m).
\tag{FG2}
\]

There is `epsilon>0` such that every `beta` in `(beta_c-epsilon,beta_c]` also satisfies (FG2). Therefore there is no valid implication, applicable uniformly to these models and using only (FG2) plus hypotheses also valid in this interval, from (FG2) to

\[
\text{a nonzero scaling limit of }
 c a^{3-\Delta}\sum_x\sigma_x f(ax),
 \qquad \Delta<3/2.
\tag{FG3}
\]

This covers an existential `Delta in (1/2,1)`, and the normalization constant may depend on beta.

**Proof.** The persistence of strict inequalities follows from Lemma 2.1 and finite-volume continuity. For every fixed `beta<beta_c`, sharpness gives

\[
\chi(\beta)=\sum_z G_\beta(0,z)<\infty.
\tag{FG4}
\]

For a real Schwartz function `f`, Young's convolution inequality, or the inequality `2|uv|<=u^2+v^2`, gives

\[
\begin{aligned}
\operatorname{Var}_{\mu_\beta^{\mathrm f}}
\left(ca^{3-\Delta}\sum_x\sigma_x f(ax)\right)
&\le c^2a^{6-2\Delta}\chi(\beta)
       \sum_x |f(ax)|^2\\
&=O_{\beta,c,f}(a^{3-2\Delta})\longrightarrow0.
\end{aligned}
\tag{FG5}
\]

Thus every such smear converges in `L^2` to zero. This contradicts the proposed nonzero conclusion at each of the nearby subcritical parameters. No central limit theorem or fourth-cumulant decay theorem is required. The result is an obstruction to this form of certificate, not a disproof of the critical statement. ∎

**Consequences for actual LP/SDP designs.** Finite Gibbs identities, probability positivity, translation/cubic symmetries, reflection positivity, GKS, and GHS all remain valid subcritically. Adding any finite set of inequalities with strictly positive margins does not remove the obstruction. Likewise a strictly positive finite matrix margin is an open condition on its entries. For example, observing a super-volume variance growth ratio at a finite collection of radii does not permit a beta-uniform induction to all radii: a nearby subcritical model can mimic those scales before crossing over.

An exact `beta=beta_c` restriction is not an open finite condition and is outside the proposition. One useful already-public critical input is the sharpness family

\[
\varphi_\beta(S)=
\sum_{x\in S,\ y\notin S}
\tanh(\beta J_{xy})
\langle\sigma_0\sigma_x\rangle_{S,\beta,0}^{\mathrm f},
\qquad
\varphi_{\beta_c}(S)\ge1
\quad\text{for every finite }S\ni0.
\tag{FG6}
\]

The quantifier over all finite `S` is essential. A finite subfamily does not generally replace it. A certified `varphi_beta(S)<1` proves subcriticality, whereas failure to find such an `S` is not a supercritical certificate. The parameter bracket and the analytic use of criticality should therefore be recorded separately.

The conclusion also does **not** rule out bounding the scalar boundary ratio

\[
u_R=\frac{\langle S_{B_R}\rangle_{B_{2R}}^+}
{\sqrt{\operatorname{Var}_{\mu_\beta^{\mathrm f}}S_{B_R}}}
\]

by a finite-window induction in a beta interval. A bound of that type is compatible with subcriticality; the session-2 pressure bridge uses an additional critical pressure input to draw non-Gaussian conclusions.

## 3. A quantitative localization bound for the positive pinned budget

All expectations in this section are in a zero-field finite ferromagnetic Ising model, or in its infinite-volume free limit. Let `w_i>=0` be summable and put

\[
X=\sum_iw_i\sigma_i,\qquad
v=\mathbb E X^2,\qquad G_{ij}=\mathbb E\sigma_i\sigma_j.
\]

Define

\[
D_{ijkl}=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
\qquad
H_i(j,k,l)=-\kappa_3(\sigma_j,\sigma_k,\sigma_l\mid\sigma_i=+).
\tag{FG7}
\]

The indices may repeat. Conditioning one spin to plus leaves ferromagnetic pair interactions and nonnegative fields; multivariate GHS therefore gives `H_i(j,k,l)>=0`. The exact conditional-moment computation in session-2 `conditional-nonlinearity.md` gives its pointwise form

\[
D_{ijkl}=2G_{ij}G_{ik}G_{il}+H_i(j,k,l).
\tag{FG8}
\]

The standard zero-field Lebowitz bound is

\[
0\le D_{ijkl}\le2G_{ij}G_{kl}.
\tag{FG9}
\]

For completeness, the upper bound in (FG9) follows directly by duplicating the spins. For independent copies `sigma,sigma'`, put `q=(sigma-sigma')/2` and `t=(sigma+sigma')/2`. Spin flip gives `E q_iq_j=G_ij/2` and `E t_kt_l=G_kl/2`; direct expansion gives

\[
D_{ijkl}=2G_{ij}G_{kl}-8\mathbb E(q_iq_jt_kt_l).
\]

The last expectation is nonnegative: condition on the set of disagreement sites. On that set the nonzero `q` spins, and on its complement the nonzero `t` spins, are independent zero-field ferromagnetic Ising systems with doubled couplings. Their even monomial correlations are nonnegative by GKS; terms with incompatible memberships vanish. This also handles repeated indices. Lower positivity in (FG9) is the ordinary Lebowitz inequality (or follows from (FG8)).

For a radius `L`, let `B_L(i)` be an l-infinity lattice box. Isolate the portion where all three moving sites lie near the pin:

\[
\mathcal K_{\le L}(w)=
\sum_iw_i\sum_{j,k,l\in B_L(i)}
w_jw_kw_lH_i(j,k,l),
\qquad
v_i(L)=\operatorname{Var}\left(\sum_{j\in B_L(i)}w_j\sigma_j\right).
\tag{FG10}
\]

### Proposition 3.1: local pinned budget bound

\[
\boxed{
0\le\mathcal K_{\le L}(w)
\le2v\sup_i v_i(L).
}
\tag{FG11}
\]

**Proof.** Equations (FG8)--(FG9) give

\[
\begin{aligned}
\mathcal K_{\le L}(w)
&\le2\sum_iw_i
\left(\sum_{j\in B_L(i)}w_jG_{ij}\right)
\left(\sum_{k,l\in B_L(i)}w_kw_lG_{kl}\right)\\
&\le2\sup_i v_i(L)
\sum_iw_i\sum_jw_jG_{ij}
=2v\sup_i v_i(L).
\end{aligned}
\]

GKS makes the enlargement of the `j` sum valid. Every series is nonnegative; finite-source truncation and monotone convergence justify the summable-source version. ∎

An equivalent block formulation can be useful in an implementation. For disjoint blocks `B`, let `X_B` be their partial sources and `v_B=Var X_B`. Then

\[
0\le\sum_B[-\kappa_4(X_B)]
\le2\sum_Bv_B^2
\le2v\sup_Bv_B.
\tag{FG12}
\]

The first inequality is the sign of every fourth Ursell coefficient; `sum_B v_B<=v` uses nonnegative cross covariances. Cross-block fourth cumulants remain outside this local sum.

### Three-dimensional infrared consequence

Use the existing actual-model infrared susceptibility bound `chi_r<=C_IR(r+1)^2`. If `||w||_infinity<=b A`, then

\[
v_i(L)\le b^2A^2 |B_L|\chi_{2L}
\le C A^2b^2(L+1)^5.
\]

Consequently,

\[
\boxed{
\mathcal K_{\le L}(w)
\le C A^2v b^2(L+1)^5.
}
\tag{FG13}
\]

For a fixed nonnegative Schwartz profile `psi`, take `w_i=b_R psi(i/R)` and `A=||psi||_infinity`. If `v_R` is bounded and `b_R=c R^{-(3-Delta)}`, then

\[
\mathcal K_{\le L_R}(w_R)\to0
\quad\text{whenever}\quad
L_R=o\!\left(R^{(6-2\Delta)/5}\right).
\tag{FG14}
\]

This is a necessary localization threshold under the named upper inputs, not a claimed sharp threshold or a new critical exponent.

For the actual pressure normalization, use the already recorded inputs

\[
b_R=P^{-1}(R^{-3}),\qquad
P(h)\ge A_0h^{4/3},\qquad
\sup_Rv_R<\infty.
\tag{FG15}
\]

The pressure lower bound gives `b_R<=A_0^(-3/4)R^(-9/4)`. Hence

\[
\boxed{
L_R=o(R^{9/10})
\quad\Longrightarrow\quad
\mathcal K_{\le L_R}(w_R)\longrightarrow0.
}
\tag{FG16}
\]

The exponent `9/10` is just the quotient `(9/2)/5` from these existing upper inputs. It does not use an assumed anomalous exponent or noncollapse.

Since `H>=0`, the remaining budget is exactly the nonnegative complementary sum over triples with at least one site farther than `L_R` from the pin. If a continuum pinned budget has positive liminf, that entire positive liminf must lie in this complementary part for every sequence satisfying (FG16). Tiling or translating a certificate with fixed support cannot change this conclusion; it only reuses contributions whose total is bounded by (FG11). A propagation argument must quantitatively generate cross-block terms or control an observable, such as `u_R`, from which those terms can subsequently be inferred.

## 4. Optional side result: exact positive transport through two-terminal components

Let a finite zero-field ferromagnetic Ising graph have a set `C` containing `x`, with all edges from `C` to its complement ending at `S={u,v}`. The vertices `u,v` are not in `C`. Assume `a,b,c,y` lie outside `C`. There may be arbitrary cycles inside and outside `C`, and arbitrary nonnegative pair couplings.

The Markov property and spin flip give

\[
\mathbb E[\sigma_x\mid\sigma_{V\setminus C}]
=m_x(\sigma_u,\sigma_v)
=A\sigma_u+B\sigma_v.
\tag{FG17}
\]

Indeed an odd function of two signs has only these two Walsh coefficients. Let `m_{++}=m_x(+,+)` and `m_{+-}=m_x(+,-)`. Boundary monotonicity and spin flip imply

\[
-m_{++}\le m_{+-}\le m_{++},
\qquad
A=(m_{++}+m_{+-})/2\ge0,\quad
B=(m_{++}-m_{+-})/2\ge0.
\tag{FG18}
\]

Also `A+B=m_{++}<=1`. Every observable involving only the outside spins may be multiplied through (FG17). Thus for

\[
D_z^{abc}=-\kappa_4(\sigma_z,\sigma_a,\sigma_b,\sigma_c)
\]

one has the exact relations

\[
\boxed{
D_x^{abc}=A D_u^{abc}+B D_v^{abc},
\qquad
G_{xy}=A G_{uy}+B G_{vy}.
}
\tag{FG19}
\]

Consequently, if `D_u^{abc}>=G_uy D_y^{abc}` and `D_v^{abc}>=G_vy D_y^{abc}`, the same inequality holds with `u,v` replaced by `x`. For a single terminal `u`, it reduces to the exact equality `D_x^{abc}=G_xu D_u^{abc}`. Compositions of such source-avoiding eliminations preserve the nonnegative transfer weights.

This extends the particular degree-at-most-two vertex computation in the Phase-1 source to whole two-terminal components. It does not prove a new general one-leg comparison. At three terminals the odd boundary expansion contains a cubic term; the above positive linear propagation no longer follows. It also cannot be used when a source `a,b,c` lies inside the eliminated component, because the products then depend on more than its conditional first moment.

## 5. Historical failed route and the inherited resolution

The first batch treated the following Phase-1 target as unresolved:

\[
D_x^{abc}\ge G_{xy}D_y^{abc}
\tag{FG20}
\]

for arbitrary ferromagnetic finite graphs and five distinct sites. Under a plus pin at `y`, its difference is exactly

\[
\sum_{\mathrm{cyc}(a,b,c)}G_{bc}
\operatorname{Cov}_{y+}(\sigma_x,\sigma_a)
-\operatorname{Cov}_{y+}(\sigma_x,\sigma_a\sigma_b\sigma_c).
\tag{FG21}
\]

A three-current injection was considered between source tuples `(xa,bc,empty)` and `(ya,bc,xy)`. Switching an `x-y` path between the first and third currents changes the first source pair as needed, but it can destroy the original intersection with the second current. No injection preserving that full defect was constructed. A union-bound attempt has the same issue: the required source-switching admissibility indicators do not disappear when the first current has four sources. It is invalid to replace the resulting restricted current sum by an unrestricted product of partition functions.

Exploratory floating-point finite-graph searches found no counterexample in the sampled models. Those searches do not establish any inequality, parameter interval, or certificate, and are not used above. The subsequently read Phase-1 theorem proves (FG20) by a different source-pair-in-target comparison: the component ratio is controlled by GKS, and source-exact switching produces a positive root-multiplicity remainder. It retains the current normalizations that the failed attempt here did not control. We adopt that author derivation at its stated scope; it is not a new theorem of this batch and its checker was not rerun. The remaining issue is a collective scale budget, not the sign of (FG20).

## 6. Source ledger and scope

- Session-2 [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md), read in full: the positive pinned decomposition, its vanishing one-spin-regression term, and the remaining uniform lower-bound gap. Section 3 here sharpens its location in space; it does not claim its lower bound.
- Session-2 [scalar-boundary-entropy.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md), read in full: the `u_R` pressure bridge and the actual infrared susceptibility upper bound.
- Session-2 [pressure-record-selection.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md), relevant Section 2 and compactness passages read: `P(h)>=A_0h^(4/3)` and the pressure-family variance upper input. These are adopted solely for (FG15)--(FG16); no endpoint OS or continuum rotation input is used in this note.
- H. Duminil-Copin and V. Tassion, [A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model](https://arxiv.org/abs/1502.03050v3), Theorem 2.1 and Section 2.1--2.2; [author PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf): finite subcritical susceptibility and the exact finite-size criticality family (FG6). The relevant statements were read from the primary PDF. Their theorem is used only in Section 2.
- J. L. Lebowitz, [GHS and other inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf), *Commun. Math. Phys.* 35 (1974), 87--92, equations (2.2)--(2.5) and the first remark on p.91: the duplicate-spin framework and four-point upper bound. A direct proof of the particular upper inequality used here is included above.
- Phase-1 [local-dlr-four-point-amputation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-dlr-four-point-amputation.md), read in full: the degree-two calculation and unresolved one-leg defect, equations (4.3)--(4.4). The present two-terminal statement retains the source-exclusion condition and does not resolve that note's generic cone.
- Phase-1 [exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md), read in full in the second batch: Theorem 1 and Section 7 resolve the full-defect one-leg inequality in that earlier source. This later result supersedes the first batch's open-status claim, while the earlier failed method remains correctly identified as unsuccessful.

Sections 2--4 contain the derivations of this batch. No scale-uniform boundary-ratio bound, positive continuum pinned budget, anomalous exponent, fixed pure-power amplitude, full-sequence uniqueness, or special conformal covariance is proved.
