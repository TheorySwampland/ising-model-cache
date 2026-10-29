# Microscopic overlap cycles and a paid source-weighted deletion budget

Date: 2026-10-28 (America/Los_Angeles). Fifteenth exploration batch, based on `main@05897c0494ea356df13b8359859bce37649d4ac5` and the unchanged session-1 batch-14 manuscripts. The unit `ENTRY.md` was reread in full. Author-level exploration with complete derivations; no independent review.

## Outcome

The actual dense reveal family suggested by the overlap spectral constraint cannot have a small probability of *any* FK bipartite cycle. In the original critical cubic model, its microscopic parallel cycles proliferate at least at an exponential-in-`R` rate. This rigorously rules out the unweighted forest event as the controlling mechanism for that family.

Nevertheless, the spectral constraint pays the *source-weighted cost of duplicate revealed overlap labels*. Collapsing each common FK intersection cell to its heaviest source mark loses at most `(s/2)` of the expected original mark mass at spectral budget `s`. This assertion is a geometric budget, and its FK-dependent selection is not substituted for an actual observed channel.

A separate, implementable spin-independent deletion removes all revealed pairs within a prescribed lattice distance. A local reveal-density estimate permits this distance to grow to infinity in the actual critical dense family while the observation budget stays fixed and the entire existing linear odd-response lower bound is asymptotically retained. The surviving even response and growing-diameter cycle feedback remain unproved.

## Source and adopted input

Keep a finite free ferromagnetic nearest-neighbor cubic Ising graph at inverse temperature `β>0`, or the specified critical free state after the fixed finite-observation passage described below. Let

\[
X=\sum_xw_x\sigma_x,\quad w_x≥0,\quad
C=EX^2>0,\quad g_i=EX\sigma_i,\quad a_i=g_i^2/C.
\tag{MC1}
\]

Take two independent original replicas and set `q_i=σ_iτ_i`. On a finite observation set `I`, write

\[
G_{ij}=E\sigma_i\sigma_j,
\qquad K_{ij}=G_{ij}^2.
\]

The reveal set `J` includes vertices independently with probabilities `p_i`, independently of the spins and both FK configurations. Assume

\[
D_{\sqrt p}K D_{\sqrt p}\preceq sI,
\qquad 0<s<1,
\qquad
S_p:=\sum_i p_i a_i^2.
\tag{MC2}
\]

For a feasible Gaussian allocation `D_u K D_u\preceq I`, the usual choice `p_i=s u_i^2` has `S_p=sA`, where `A=\sum_i u_i^2 a_i^2` is the unchanged physical signal.

The adopted overlap identities, physical comparison and FK bipartite graph representation are [retained-response-13.md](retained-response-13.md), ER13–ER16, ER24–ER30 and OC1–OC10. In particular the original odd source is `r=E[XX'/C\mid q]`, with `Er=0` and `E[rq_i]=a_i`. The compact-source signal scale and the original infrared upper bound are attributed to [overlap-signal-13.md](overlap-signal-13.md), SG24–SG30 and its source ledger. No new susceptibility lower bound or positive signal floor is imported.

## A finite-energy FK fact

Use the FK bond parameter `p_FK=1-e^{-2β}` and cluster weight two. Conditional on every other edge, the open probability of an edge is either `p_FK` or

\[
\frac{p_{\mathrm{FK}}}{p_{\mathrm{FK}}+2(1-p_{\mathrm{FK}})}
=\tanh\beta=:b_\beta>0.
\tag{MC3}
\]

The alternatives correspond respectively to its endpoints already being connected or not. Thus every edge has conditional open probability at least `b_β`, under arbitrary previously exposed edges and any free/wired boundary configuration. For two independent FK replicas, both copies of a specified edge have conditional probability at least `b_β^2` to be open. Conditioning on past events involving other edges does not change this lower bound: first condition on all those other edges and average.

For vertices with a contained lattice path of length `ℓ`, exposing that path edge by edge gives

\[
G_{ij}=P_{\mathrm{FK}}(i\leftrightarrow j)
\ge b_\beta^\ell,
\qquad K_{ij}\ge b_\beta^{2\ell}.
\tag{MC4}
\]

These are elementary FK edge-odds consequences, not an extra critical correlation theorem.

## Dense admissible reveal forces many microscopic cycles

Let `I_R` be a cubic lattice box of side comparable to real `R`, and define its actual overlap row bound

\[
B_R^{\mathrm{row}}:=\max_{i\in I_R}\sum_{j\in I_R}K_{ij}≥1.
\]

Choose uniform reveal probability

\[
p_R=s/B_R^{\mathrm{row}},\qquad 0<s<1.
\tag{MC5}
\]

This satisfies MC2 by the nonnegative matrix row-sum bound. For the critical cubic state, the adopted pointwise infrared estimate `G(x)≤C/(1+|x|)` implies

\[
B_R^{\mathrm{row}}\le C_0R
\tag{MC6}
\]

for all real sufficiently large `R`. No power law or exponent existence is assumed.

Choose `M_R≥c_0R^3` vertex-disjoint nearest-neighbor edges inside the box. For each such physical edge `e={i,j}`, let `E_e` be the event that both endpoints are revealed and `e` is open in both FK replicas. Conditional on the preceding events in any fixed order,

\[
P(E_e\mid\text{preceding events})\ge q_R:=b_{\beta_c}^2p_R^2.
\tag{MC7}
\]

The current endpoint-reveal indicators are independent of the past because the physical edges are vertex-disjoint. MC3 pays the FK part even after averaging over past success/failure events. The number `N_R` of such events therefore stochastically dominates `\mathrm{Bin}(M_R,q_R)`, by the usual sequential uniform-variable coupling.

Each success creates two parallel edges in the bipartite FK cluster graph `H_J`: the two sites belong to the same first-replica FK cluster and the same second-replica FK cluster. Their two incidence edges form a cycle. The cycle vectors of the chosen successes have disjoint supports in the observed-site edge set, so they are linearly independent over `\mathbb F_2`, even when several pairs share the same cluster vertices. Hence its cycle rank satisfies

\[
\ell(H_J)\ge N_R.
\tag{MC8}
\]

Consequently

\[
\boxed{
P(\ell(H_J)=0)\le e^{-M_Rq_R}
\le e^{-c_1s^2R},
}
\tag{MC9}
\]

and, by the elementary binomial lower-tail bound,

\[
\boxed{
P(\ell(H_J)\ge M_Rq_R/2)
\ge1-e^{-M_Rq_R/8}.
}
\tag{MC10}
\]

In particular, at every fixed positive spectral budget `s`, the cycle rank tends to infinity in probability. The stronger scale in MC10 is `R^3p_R^2`; MC6 only simplifies it to an at-least-linear-in-`R` statement. From the same domination,

\[
E[2^{\ell(H_J)}]\ge(1+q_R)^{M_R}.
\tag{MC11}
\]

This last expectation concerns the graph's rank, not the marginal overlap density at a fixed external label vector. In the actual generative experiment its labels always obey all cycles, so the conditional geometry likelihood from ER14 equals `2^{\ell(H_J)}` on the sampled compatible labels.

To connect directly with ER17, write `b_J=P_{\omega,\omega'}(H_J\text{ has a cycle})`. MC9 gives

\[
E_J(1-b_J)\le e^{-c_1s^2R}.
\]

Thus with probability at least `1-e^{-c_1s^2R/2}` over `J`,

\[
1-b_J\le e^{-c_1s^2R/2}.
\tag{MC12}
\]

The global forest probability is therefore exponentially small for typical actual reveal sets. A fixed positive lower bound on `1-b_J` cannot be an input for this dense family. This does **not** prove that ER17's source-weighted `K_X(J)` is large: its numerator may have special source cancellations, and its unconditional-variance branch remains valid. It proves only the failure of the unweighted global-forest payment.

## The spectral budget pays weighted parallel-cycle deletion

Now allow any finite observation set and any allocation satisfying MC2. For the pair of FK configurations, let `\mathscr C` be the common refinement: two sites are in the same cell precisely when they are in the same FK cluster in both replicas. Therefore

\[
P(i,j\text{ lie in the same cell})=G_{ij}^2=K_{ij}.
\tag{MC13}
\]

Within each nonempty `J∩D`, `D∈\mathscr C`, retain one vertex with maximum deterministic mark `a_i^2`, resolving ties by any fixed order. Denote the total discarded mark mass by

\[
L_{\parallel}:=\sum_{i\in J}a_i^2
-\sum_{D\in\mathscr C}\max_{i\in J\cap D}a_i^2,
\]

where an empty maximum is zero. A deterministic weighted-cell inequality gives

\[
L_{\parallel}
\le\sum_{i<j}\mathbf1_{\{i,j\in J\}}
\mathbf1_{\{i,j\text{ in the same cell}\}}
\min(a_i^2,a_j^2).
\tag{MC14}
\]

Indeed each discarded vertex can be paired with the retained maximum of its cell, charging its weight exactly once; summing all cell pairs only increases the charge. As `\min(a_i^2,a_j^2)≤a_i a_j`, independence of `J` and the FK configurations yields

\[
\begin{aligned}
E L_{\parallel}
&\le\sum_{i<j}p_i p_j K_{ij}a_i a_j\\
&=\frac12\left[(pa)^TK(pa)-\sum_i p_i^2a_i^2\right]\\
&\le\frac{s}{2}S_p-\frac12\sum_i p_i^2a_i^2
\le\frac{s}{2}S_p.
\end{aligned}
\tag{MC15}
\]

The spectral step uses `v_i=\sqrt{p_i}a_i` and MC2:
`(pa)^TK(pa)=v^TD_{\sqrt p}KD_{\sqrt p}v≤s\|v\|^2=sS_p`.

Thus

\[
\boxed{
E\sum_{D\in\mathscr C}\max_{i\in J\cap D}a_i^2
\ge(1-s/2)S_p.
}
\tag{MC16}
\]

For `p_i=s u_i^2`, the lost mass is at most `s^2A/2` and the retained mass at least `s(1-s/2)A`. This is uniform in the number of observations and in the size of the collective original spin covariance eigenvalue. No row-sum assumption and no small probability of *any* cycle are required.

The selection in MC14 depends on hidden FK geometry. Its selected set, or the reasons for deletion, can reveal information about the geometry and about `X^2`. Consequently MC16 is **not** a new erasure-channel theorem and cannot replace the actual posterior by the pruned graph. It pays a deterministic-mark budget for parallel cycles. Longer cycles involving different common-refinement cells remain, and source-geometry feedback still requires a separate estimate.

## Spin-independent microscopic separation with an actual odd lower bound

Fix an integer lattice distance `L≥1` and suppose all relevant distance-`≤L` pairs have a path of that length in the original graph. This holds for the full lattice and for cubic observation boxes in sufficiently large free volumes. Set

\[
k_L:=b_\beta^{2L}>0.
\tag{MC17}
\]

Given the independent original reveal set `J`, list its vertices in decreasing order of `a_i^2` with fixed tie breaking. Greedily retain a vertex unless a previously retained vertex lies at `\ell^1` distance at most `L`. Denote the retained set by `J^{[L]}`. It is a deterministic function of `J`, the lattice and the original prior marks. In particular it is independent of the spins and FK configurations.

Every discarded vertex `i` has a retained witness `j` with `a_j≥a_i` and `|i-j|_1≤L`. Charge `a_i^2≤a_i a_j` to that pair. This gives

\[
\sum_{i\in J\setminus J^{[L]}}a_i^2
\le\sum_{\substack{i<j\\|i-j|_1≤L}}
\mathbf1_{\{i,j\in J\}}a_i a_j.
\]

MC4 gives `K_{ij}≥k_L` on these pairs. The same spectral calculation as MC15 therefore yields

\[
\boxed{
E\sum_{i\in J^{[L]}}a_i^2
\ge\left(1-\frac{s}{2k_L}\right)_+S_p.
}
\tag{MC18}
\]

This is an implementable observation family; no FK oracle is used. To convert its retained mark mass into a true response, use the single common estimator

\[
Z_L:=\sum_{i\in J^{[L]}}a_i q_i.
\]

The actual observation records `J^{[L]}` and `q_{J^{[L]}}`. Since the selection is spin-independent,

\[
E[rZ_L]=E\sum_{i\in J^{[L]}}a_i^2.
\]

Moreover all `a_i,K_{ij}` are nonnegative, and the deletion coupling gives
`P(i,j\in J^{[L]})≤p_i p_j`, `P(i\in J^{[L]})≤p_i`. Hence

\[
\begin{aligned}
E Z_L^2
&\le S_p+2\sum_{i<j}p_i p_j a_i a_jK_{ij}\\
&\le(1+s)S_p.
\end{aligned}
\]

Projection onto `Z_L` proves the actual odd-response estimate

\[
\boxed{
E\left(E[r\mid J^{[L]},q_{J^{[L]}}]\right)^2
\ge
\frac{(1-s/(2k_L))_+^2}{1+s}\,S_p.
}
\tag{MC19}
\]

For `p_i=s u_i^2` with a feasible original allocation and `0<s≤\min(k_L,1)`, this is at least `sA/8`. Thus any original macroscopic signal floor survives removal of all bounded-distance query pairs at a fixed positive budget, with constants depending on `L` and the original coupling but not on the source scale.

The actual even variance decreases under this deletion by conditional projection, and the physical reveal deficit decreases by the adopted pinned FKG comparison. Neither fact supplies a lower bound on that physical deficit from MC19 alone: its remaining even variance must still be paid. If a future source-specific argument gives an even variance below `sA/16` for this same separated observation, the original deficit is at least `sA/16`. Such an estimate is not asserted here.

The finite-energy estimate MC19 alone would force the budget toward zero as `L` grows. The actual sparsity of the admissible dense reveal gives a substantially stronger bound, proved next.

## Growing separation at fixed spectral budget

Define the local reveal load

\[
\lambda_L(p):=\max_{i\in I}\sum_{\substack{j\in I\\0<|i-j|_1≤L}}p_j.
\tag{MC20}
\]

The same deterministic charge for the greedy deletion, followed only by `2a_i a_j≤a_i^2+a_j^2`, gives

\[
\begin{aligned}
E\sum_{i\in J\setminus J^{[L]}}a_i^2
&\le\sum_{\substack{i<j\\|i-j|_1≤L}}p_i p_j a_i a_j\\
&\le\frac12\sum_i p_i a_i^2
             \sum_{\substack{j\\0<|i-j|_1≤L}}p_j\\
&\le\frac{\lambda_L(p)}2 S_p.
\end{aligned}
\tag{MC21}
\]

This calculation does not use finite energy, a pair-correlation lower bound, or comparability of the source marks. Combining it with the same actual estimator variance as above yields

\[
\boxed{
E\left(E[r\mid J^{[L]},q_{J^{[L]}}]\right)^2
\ge
\frac{(1-\lambda_L(p)/2)_+^2}{1+s}\,S_p.
}
\tag{MC22}
\]

In the original critical dense family MC5, lattice counting gives

\[
\lambda_L(p_R)\le C_1s\frac{L^3}{B_R^{\mathrm{row}}}.
\tag{MC23}
\]

The original critical bubble divergence, adopted and attributed in SG's source ledger, implies `B_R^{row}→∞`: a box-center row contains the usual centered truncated bubble. Choose, for example,

\[
L_R=\max\left(1,\left\lfloor(B_R^{\mathrm{row}})^{1/4}\right\rfloor\right).
\tag{MC24}
\]

Then `L_R→∞`, while MC6 gives `L_R=O(R^{1/4})`, and

\[
\lambda_{L_R}(p_R)\le C_2s(B_R^{\mathrm{row}})^{-1/4}\longrightarrow0.
\tag{MC25}
\]

With the feasible uniform strengths `u_i=(B_R^{row})^{-1/2}` and their unchanged signal `A_R`, MC22 proves

\[
\boxed{
E\left(E[r_R\mid J_R^{[L_R]},q_{J_R^{[L_R]}}]\right)^2
\ge\frac{sA_R}{1+s}
\left(1-C_3s(B_R^{\mathrm{row}})^{-1/4}\right)_+^2.
}
\tag{MC26}
\]

Thus at any fixed `0<s<1`, the actual reveal family can be chosen with growing minimum lattice spacing while losing only `o(A_R)` in this odd-response lower bound. The source amplitude, the source function and the physical radius are unchanged. If the same original signal has a floor on some stated scale set, that exact scale-set floor survives; no new floor or upgrade from selected to all scales is inferred.

Every cycle in the selected bipartite graph uses at least two distinct observed-site edges. Their original physical locations are separated by more than `L_R`. Consequently no cycle whose observed-site support has bounded lattice diameter survives for large `R`. This removes the microscopic obstruction MC9 from the selected observation, while allowing all genuine growing-diameter cycles and all critical FK interactions. It does not claim that the selected bipartite graph is a forest.

An explicit choice independent of the unknown bubble value is available if the quantitative bubble lower bound already recorded in SG is used: `B_{16n}^2≥c\log n` in dimension three implies `B_R^{row}≥c'\sqrt{\log R}`. For example `L_R=\lfloor(\log R)^{1/12}\rfloor` gives `\lambda_{L_R}(p_R)=O_s((\log R)^{-1/4})`. This is a corollary of that adopted quantitative input, not a newly proved lower bound. The bubble-adaptive choice MC24 needs only divergence.

### The separation range has a geometric ceiling

For the compact positive source and a positivity observation box in SG26–SG27, the prior marks satisfy, uniformly inside that box,

\[
c_f\frac{\chi_R}{R^3}\le a_i
\le C_f\frac{\chi_R}{R^3}.
\]

Hence its uniform reveal mark mass is
`S_{p_R}\asymp_f s\chi_R^2/(R^3B_R^{row})`. Any set in that fixed physical-size box with pair distances greater than `L` contains at most `C(R/L+1)^3` vertices by disjoint small-cube packing. If `1≤L≤cR`, its total prior mark mass is therefore at most `C_f\chi_R^2/(R^3L^3)`. Thus every such separated set `T`, random or deterministic, obeys

\[
\frac{\sum_{i\in T}a_i^2}{S_{p_R}}
\le\frac{C_f B_R^{\mathrm{row}}}{sL^3}.
\tag{MC27}
\]

In particular, separation much larger than `(B_R^{row})^{1/3}` cannot retain a positive fraction of the original uniform reveal's prior mark mass at fixed `s`. Conversely MC23 permits any growing `L_R` with `L_R^3/B_R^{row}→0` at asymptotically zero relative mark cost. This identifies the useful separation scale up to constant and vanishing-fraction choices. It is a statement about the displayed original linear signal certificate; it is not an upper bound on all possible nonlinear information in a much sparser observation.

## Deterministic mask extraction and the retained collective mode

The separation procedure does not turn the observation into a weak core. This can be quantified without an estimate of its surviving even response.

For any deterministic mask `T⊂I`, define, with value zero for an empty or zero-mark mask,

\[
z_X(T):=
\frac{(\sum_{i\in T}a_i^2)^2}
     {a_T^TK_Ta_T}.
\tag{MC28}
\]

The denominator is positive whenever the numerator is positive, since `K_{ii}=1` and all entries and marks are nonnegative. The same scalar projection used above gives

\[
0\le z_X(T)
\le E(E[r\mid q_T])^2\le Er^2\le1.
\tag{MC29}
\]

The final inequality follows directly from conditional Jensen and replica independence:
`Er^2≤E[(XX'/C)^2]=1`. Conditional scalar projection before averaging, followed by Cauchy–Schwarz in the mask variable, proves

\[
E_T z_X(T)
\ge\frac{(E_T\sum_{i\in T}a_i^2)^2}
          {E_T[a_T^TK_Ta_T]}.
\tag{MC30}
\]

Thus MC22 and MC26 hold with their left sides replaced by `E_Tz_X(T)`, a potentially stronger statement for extraction. Put

\[
b_R:=\frac{sA_R}{1+s}
\left(1-C_3s(B_R^{\mathrm{row}})^{-1/4}\right)_+^2.
\]

For the actual pruned mask `T_R=J_R^{[L_R]}`, `E z_{X_R}(T_R)≥b_R`. If the original allocation has `A_R≥a_*>0` on a specified unbounded scale set, then for all sufficiently large scales in that same set one may take, for example,

\[
b_0=\frac{s a_*}{4(1+s)}>0,
\qquad E z_{X_R}(T_R)≥b_0.
\]

Since `0≤z≤1`,

\[
\boxed{
P\bigl(z_{X_R}(T_R)≥b_0/2\bigr)
\ge\frac{b_0}{2-b_0}>0.
}
\tag{MC31}
\]

This is a uniform positive-probability family of actual spin-independent masks, each with the growing separation and a deterministic linear odd certificate. At least one deterministic separated mask exists at every stated scale. A fixed finite ordering of the subsets of `I_R` can select the first one satisfying the certificate; no new random or scale-dependent source is introduced.

The extracted masks may simultaneously be required to have vanishing spatial density. Write `n_R=|I_R|\asymp R^3` and `m_R=E|J_R|=s n_R/B_R^{row}`. MC6 gives `m_R≥c_sR^2→∞`. The pre-pruning set has a binomial cardinality, so

\[
P(|J_R|>2m_R)\le e^{-m_R/3}\longrightarrow0.
\tag{MC31a}
\]

Since `T_R⊂J_R`, intersecting this event's complement with MC31 leaves probability at least half of `b_0/(2-b_0)` for all sufficiently large stated scales. Hence one can choose the deterministic good masks with

\[
|T_R|\le\frac{2s n_R}{B_R^{\mathrm{row}}}
=O_s(R^3/B_R^{\mathrm{row}}),
\qquad \frac{|T_R|}{|I_R|}\longrightarrow0.
\tag{MC31b}
\]

The cardinality restriction is imposed on the same masks carrying the source certificate; it is not an independent choice of another sparse set.

To connect this certificate to the original allocation signal, for a nonzero-mark mask `T` set

\[
d_i^{(T)}=\frac{a_i}{(K_Ta_T)_i}\quad(a_i>0),
\qquad d_i^{(T)}=0\quad(a_i=0).
\tag{MC32}
\]

The Schur allocation from SG5 gives `D_{\sqrt{d^{(T)}}}K_TD_{\sqrt{d^{(T)}}}\preceq I`. For completeness, the positive vector `v_i=\sqrt{a_i(K_Ta_T)_i}` satisfies `Mv=v` on active coordinates; the weighted Schur bound gives `\|M\|≤1`, and zero coordinates have zero rows. Moreover `d_i^{(T)}≤1`, since `(K_Ta_T)_i≥a_i`. Cauchy–Schwarz then gives

\[
A_T:=\sum_{i\in T}d_i^{(T)}a_i^2
=\sum_{i\in T}\frac{a_i^3}{(K_Ta_T)_i}
\ge z_X(T).
\tag{MC33}
\]

The variational allocation itself is a reused SG mechanism; the new use is on the physically separated masks extracted from MC26.

The joint source/spin covariance has the Schur complement bound `g_Tg_T^T/C\preceq G_T`, whence `\sum_{i\in T}a_i≤\|G_T\|_{op}`. Therefore

\[
A_T\le(\max_{i\in I}a_i)\,\|G_T\|_{op}.
\tag{MC34}
\]

For the compact source, SG27–SG28 have already paid `\max_i a_i≤C_f\chi_R/R^3≤C_f'/R`. Each good mask in MC31 consequently satisfies

\[
\boxed{
\|G_{T_R}\|_{op}\ge c_f b_0\frac{R^3}{\chi_R}
\ge c_f' b_0R.
}
\tag{MC35}
\]

Thus growing lattice separation coexists with an original spin covariance mode diverging at least linearly in the physical scale parameter. These masks are explicitly outside WO's bounded-spin-covariance weak-core class. Also `A_T≤|T|(\max_i a_i)^2` gives `|T_R|≥c_f b_0R^2` for the good masks.

At the same time, MC6 and MC24 give

\[
L_R\longrightarrow\infty,
\qquad
\frac{L_R}{R}\le C R^{-3/4}\longrightarrow0.
\tag{MC36}
\]

Their exclusion scale therefore grows in lattice units and shrinks in macroscopic coordinates. No positive macroscopic separation is being substituted for the original continuum probe.

### Legitimate extraction when an averaged even budget is later paid

Let `V_X(T)=\operatorname{Var}(E[X^2/C\mid q_T])` under the unchanged original state. If, for the same pruned mask law, a future argument proves

\[
E_T z_X(T)\ge b,\qquad E_TV_X(T)\le e<b,
\tag{MC37}
\]

then `E_T[z_X(T)-V_X(T)]≥c:=b-e>0`. Since `z_X(T)-V_X(T)≤1`, the elementary threshold argument yields

\[
P_T\left(z_X(T)-V_X(T)\ge c/2\right)
\ge\frac{c}{2-c}.
\tag{MC38}
\]

On every such mask, the exact physical contrast satisfies
`\mathcal D_X(T)=E(E[r\mid q_T])^2-V_X(T)≥z_X(T)-V_X(T)≥c/2`, and its deterministic feasible signal from MC33 is at least `c/2`. Thus a paid *same-law averaged* even budget would produce deterministic separated masks carrying both a physical deficit and a growing collective spin mode. No conditioning on a favorable mask event is silently applied to the even budget. MC37's even inequality remains an unproved premise, so MC38 is a transfer theorem rather than a new physical floor.

## Critical passage and scope

The finite-graph statements use only original independent replicas, their actual free FK coupling, the exact overlap covariance `K=G\circ G`, and an independent reveal mechanism. For each fixed finite source and observation set, finite free-box spin moments converge to the prescribed critical free-state moments. The source constants, the spectral inequalities and all finite-observation posterior identities therefore pass by finite-dimensional convergence; the uniform finite-energy constants do not change. The microscopic-cycle forcing proof uses finitely many original bonds at each fixed `R`, so it also passes by local FK convergence before taking `R` large. No exchange of infinite conditional disintegrations is used.

MC9–MC12 establish a genuine obstruction for the unpruned actual dense critical observation family, not an abstract counterexample. MC15–MC16 pay its source-weighted parallel-collision mark cost despite this obstruction. MC18–MC26 give a genuine spin-independent observation with growing lattice separation and asymptotically retained odd response at a fixed budget. These results do not control the source-dependent FK geometry reweighting, growing-diameter parallel or longer alternating cycles, the surviving even response, or the exact physical deficit at a fixed subunit budget. They therefore do not imply a non-Gaussian continuum field or alter the original full conformal-limit task.

## Source ledger

- [ER/OC, actual Gaussian and reveal experiments](retained-response-13.md), ER13–ER16, ER24–ER31 and OC1–OC10, supplies the original FK graph, source and physical comparison. MC does not reprove or reclassify those inputs.
- [SG, exact allocation and compact-source geometry](overlap-signal-13.md), SG5 and SG24–SG30, supplies the Schur allocation, original source envelope and relation to the signal ratio. [SC/SX](signal-collapse-13.md) records the original bubble input and the unresolved collapse alternative.
- Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), equation (1.6), Theorem 1.8 and Remark 1.9, supplies the adopted infrared upper bound, critical bubble divergence and quantitative logarithmic lower bound. The local FK edge-odds computation and the new deletion/extraction bounds are proved above.
