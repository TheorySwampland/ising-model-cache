# Weighted occupation obstruction for original hard-pin response

Date: 2026-10-30. Continuation of direction 3. Author derivation, not independently verified.

## Finite-graph statement

Let H be a finite free zero-field ferromagnetic pair-Ising graph and X=Σ_i w_i σ_i, w_i≥0, with v=Var(X)>0. Write c_i=E(Xσ_i), M=max_{w_i>0}c_i. For any ordered list i_1,…,i_n of hard plus pins (possibly adaptive, with repetitions), let A_j be the set visited by step j, v_j=Var(X|σ_{A_j}=+), and ℓ_j=v_{j-1}−v_j. The exact residual-current ellipse and jump estimate NF3–NF4 of [nonlinear-formation-clock.md](nonlinear-formation-clock.md) yield, **pathwise**, without any independence assumption on the choice of pins,

0≤ℓ_j≤min{v_{j-1},2c_{i_j}√v_{j-1}}≤2√v c_{i_j}.

Consequently, for every prefix and every stopping time τ of any adaptive pin algorithm,

v−v_τ ≤ 2√v Σ_{i∈A_τ} c_i,                 (WO1)

and, with N_τ=|A_τ|,

v−v_τ ≤ 2M√v N_τ.                           (WO2)

The sums run over **distinct** visited sites: a repeated pin has exactly zero increment. For the nonlinear-only budget Z_τ=Σ_{j≤τ}k_{i_j}(A_{j-1})/(1+m_{i_j}(A_{j-1})), the same bounds hold because 0≤Z_τ≤v−v_τ.

Thus, to produce a fixed variance or pure nonlinear loss qv, any adaptive hard-plus-pin strategy must visit sites with total original response row at least q√v/2, and at least q√v/(2M) distinct sites. This obstruction holds even if the strategy reads all previous conditional spin laws and chooses its next pin adversarially. It is not a positive response lower bound.

## Critical normalization and macroscopic coverage

For the original critical variance-one compact positive source X_R, the inherited estimates give M_R W_R≤A_f and M_R→0. Therefore any path with loss ≥q (either total or pure) must have

N≥q/(2M_R)≥q W_R/(2A_f).                  (WO3)

This supplies a deterministic, rather than annealed, minimum number of **distinct** original pin locations for every response-carrying history. It complements the response-record count result RR, which concerns the actual response-biased law and Poisson event counts, not arbitrary adaptive hard-pin lists.

There is also a spatially weighted version. For any region D, the part of the variance loss attributable to arrivals in D is bounded by 2Σ_{i∈D∩A}c_i, irrespective of arrivals outside D. Hence any response-producing strategy restricted to D requires Σ_{i∈D}c_i≥q/2. In particular, regions with Σ_{i∈D}c_i=o(1) cannot by themselves carry a fixed response fraction, even if all their sites are pinned. This is a *necessary* spatial coverage condition, not a sufficient one and not a collision lower bound.

## Proof and limits

The sole nontrivial input is the finite hard-pin inequality NF4, derived from the exact original residual-current measure and Cauchy–Schwarz; the remaining claims telescope the nonnegative conditional-variance increments. Repetitions contribute zero, and v_{j-1}≤v. Since the inequality is deterministic for every finite pin set, it survives any adaptive selection and optional stopping without a martingale or selection-information penalty. Fix R, exhaust finite free outer boxes keeping original coefficients, then let R grow. No infinite-volume complete current component is constructed.

The bound does not control how quickly an iid or physical-field record reaches the required number of sites, nor whether those sites collectively create nonlinear rather than regression loss. In particular it does not imply a uniform positive Binder floor, a macroscopic intersection probability, or the conformal scaling limit. Its purpose is to separate the **minimum occupation cost** from the still-unpaid **positive interaction production**.

Sources: [nonlinear-formation-clock.md](nonlinear-formation-clock.md) NF1–NF4; [independent-pin-flow.md](independent-pin-flow.md) for the original independent visit convention; [response-record.md](response-record.md) for the distinct response-biased count law.