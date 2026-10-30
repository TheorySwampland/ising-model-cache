# Source-pair incidence and the resolution barrier in actual deletion histories

Date: 2026-10-30. Exploration continuation after batch 10, based on the exact current occupation identity (CO3), the full-history source-mask martingale (SO7–SO10), and the original complete-component deletion experiment. Author derivation, not independent verification.

## Finite theorem

Let H be a finite zero-field ferromagnetic Ising graph, w>=0, v=E(X²)>0, X=sum_x w_x sigma_x. Run the genuine sequential sourced-plus-vacuum complete-component deletion chain, retaining all source pairs e_j=(a_j,b_j), internal currents and domains. Let delta_j=v(D_{j-1})-v(D_j), omega_j=delta_j/v, and let P_H denote the law of the full history. After exhaustion sum_j omega_j=1. The variance-clock-selected source pair e has conditional law Pi_H=sum_j omega_j delta_{e_j}; by CO, E Pi_H=p, where p(a,b)=w_a w_b G_H(a,b)/v.

Write s_j=sum_{x in C_j}w_x and S_2(H)=E sum_j s_j². Define the history-dependent event E(H,e) that both source endpoints belong to the same deleted complete component. Every selected pair e_j is supported in its own C_j. Under the independent comparison Q=P_H tensor p, conditioning on the history gives

Q(E)=E [sum_j sum_{a,b in C_j} w_a w_b G_H(a,b)/v] <= S_2(H)/v,

since 0<=G_H<=1. Under the true joint law P=P_H(dH)Pi_H(de), P(E)=1. Therefore

**TV(P,Q) >= 1-S_2(H)/v.**

This is a joint full-history statement; the selected index is discarded. It does not contradict the exact equality of the marginal pair laws. The data-processing inequality for the binary E event, followed by Jensen, also yields

**I_P(H;e) >= log(v/S_2(H))**

when S_2(H)>0 (replace a negative right side by zero). Indeed, for each history Pi_H is supported on E_H, so D(Pi_H||p)>=log(1/p(E_H)), and E log(1/p(E_H))>=log(1/Ep(E_H)).

## Resolution requirement

For any predetermined q-cell partition L(e), SO10 gives TV(Law(H,L),P_H tensor p^L)<=sqrt(q B_H/3), where B_H=-kappa_4(X)/v². Suppose an event A(H,L) approximates E(H,e) under both P and Q with error at most epsilon. Then

1-S_2(H)/v-2epsilon <= TV(Law_P(H,L),Law_Q(H,L)) <= sqrt(q B_H/3),

and hence

**q B_H >= 3(1-S_2(H)/v-2epsilon)_+².**

In particular, when S_2(H)/v->0, any fixed-accuracy classifier based only on a predetermined coarse pair label requires q of order at least B_H^{-1}. This does not imply a bound on geometric diameter or on B_H itself.

## Ordinary independent pin collision on the same partition

Independently of the history, let pins arrive at site x according to a Poisson process of rate w_x. Conditional on the history, the counts N_j(T) in disjoint C_j are independent Poisson variables of means T s_j. The union bound on factorial second moments gives

P(exists j: N_j(T)>=2 | H) <= (T²/2) sum_j s_j²,

and therefore **P(collision by T)<=T² S_2(H)/2**. This includes repeated arrivals at the same site. Deleting all arrivals after the first in each component couples the full time-and-position record to a component-first-arrival record at this same error, while retaining the entire history. For N iid sites with probabilities w_x/W, the analogous bound is N(N-1)S_2(H)/(2W²).

A separate exact occupation consequence follows from CO: if A_T is the total variance-clock weight omega_j of components visited by time T, then E A_T=E_{Q_H}(1-e^{-T s(C)})<=T E_{Q_H}s(C)=T sum_x w_x c_x²/v. The last equality uses the original complete-component one-point visit identity. This controls clock mass, not the variance of the graph obtained by deleting all visited components in the original H.

## Scope and next input

These are finite-model theorems for the original source and full marked records. The decisive asymptotic input is a bound S_2(H)/v->0 uniform in free outer boxes. Such a bound requires a genuine multi-step current estimate and is **not** inferred here from CO/SO or from source-label concentration. In particular, SO's absolute O(sqrt(B_H)) coarse error cannot be treated as relative o(B_H) on a rare Binder event. The non-Gaussian amplitude, macro collision lower bound and conformal limit remain open.

References: current-occupation-law.md (CO3, CO10), source-occupation-concentration.md (SO8–SO10), native-revisit-budget.md; the finite complete-component switching framework in Aizenman–Duminil-Copin arXiv:1912.07973 Appendix A.

## Follow-up: recovery and sharper first-contact comparison

The concurrent recovery at
`db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879` restored
[native-intermediate-geometry.md](native-intermediate-geometry.md),
NI8–NI11, which already proves `S_2(H,R)<=C_f eta_R->0` uniformly in
the finite free outer box for the original critical smooth source.
Its companion [history-source-incidence.md](history-source-incidence.md),
SI6–SI15, already derives the fine-label singularity, information bound,
resolution condition and full ordinary-pin coupling. The missing input
in the original text above is therefore supplied by that recovered
proof; it is not a new conclusion of the present follow-up.

The 2026-10-31 continuation (Asia/Shanghai; 2026-10-30 UTC),
[history-component-mass.md](history-component-mass.md), adds the sharper
finite first-contact theorem
`P(x,y in one deleted component)<=G_H(x,y)`, with an exact nonnegative
defect. Consequently `S_2(H)<=v_H` for arbitrary finite nonnegative
sources, and the independent source-incidence probability obeys
`r_H<=sum_(x,y)w_xw_y G_H(x,y)^2/v_H`. The latter yields a separate
susceptibility-based information bound. Coupled to the actual response
pair estimates, the pointwise theorem also pays relative dispersion
of response markers in an independent deletion history.

The original finite proof remains unchanged. The recovered record
coupling does not factor the Gibbs law across historical components;
the new response application retains independence of the separately
sampled history. Neither supplies a uniform positive Binder amplitude.

