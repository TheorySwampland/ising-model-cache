# Gaussian overlap and exact reveal: a two-sided physical comparison

Date: 2026-10-28 (America/Los_Angeles). Fourteenth exploration batch, continuing main `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The repository `AGENTS.md`, the complete assigned `ENTRY.md`, the direction document, [WO](retained-response-12.md), the relevant [RB](retained-response-02.md) section, and frozen [GA](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md) were read. Author derivation without an independent review.

## Outcome and provenance

The actual Gaussian-overlap even response admits a comparison with independent random *exact* overlap revelation. The comparison is uniform in the prior, the number of sites, and arbitrary side information. It therefore requires neither a weak-core product approximation nor a uniform lower bound on WO's output density. The revealed overlap posterior remains the actual one; estimating it is still necessary.

The underlying scalar channel order is established information theory, not a new channel theorem. Hirche–Shaya, *Partial orders and contraction for BISO channels*, [arXiv:2504.16726v1](https://arxiv.org/html/2504.16726v1), Lemma II.2 and Theorem III.1, give the finite-output BISO contraction coefficient and the extremal erasure less-noisy comparison. Their Introduction attributes the general erasure/contraction relation to Polyanskiy–Wu, *Strong data-processing inequalities for channels and Bayesian networks* (2017), Proposition 15. The direct calculation below covers the continuous Gaussian output and explicitly proves the side-information and correlated-input form needed here. The current research increment is its source-sensitive application to the original two-replica experiment, followed by an exact finite-observation geometric reformulation. It does not prove the required macroscopic response bound.

## Scalar comparison with arbitrary side information

Let `Q` take values `±1`; let `F` be any square-integrable latent variable. A binary symmetric memoryless channel has conditional output laws `K_+`, `K_-`. Set

\[
K_*=(K_++K_-)/2,\qquad r(y)=\frac{dK_+-dK_-}{dK_++dK_-}(y).
\]

Assume the distribution of `r` under `K_*` is symmetric. Write `v=E_*r^2`. The Gaussian channel `Y=\sqrt{s}Q+Z` has precisely `r(y)=\tanh(\sqrt{s}y)`.

Fix any side information `W` such that the current channel noise is independent of `(F,W)` conditional on `Q`. Conditional on `W`, write

\[
a=E[Q\mid W],\quad h=E[F\mid W],\quad c=\operatorname{Cov}(F,Q\mid W).
\]

For `|a|<1`, the actual output density relative to `K_*` is `1+ar`, and elementary binary regression gives

\[
E[F\mid W,Y]-h=\frac{c\,r(Y)}{1+a r(Y)}.
\tag{ER1}
\]

Consequently the actual conditional explained variance is

\[
\begin{aligned}
E[(E[F\mid W,Y]-h)^2\mid W]
&=c^2E_*\frac{r^2}{1+ar}\\
&=c^2E_*\frac{r^2}{1-a^2r^2}\\
&\le\frac{v c^2}{1-a^2}.
\end{aligned}
\tag{ER2}
\]

The second equality pairs `r` and `-r`; the last inequality uses `(1-a^2)/(1-a^2r^2)≤1`. If `|a|=1`, then `Q` is fixed conditional on `W`, `c=0`, and the current channel reveals no additional information. Both sides of the comparison are then zero by definition.

An independent erasure channel that reveals `Q` with probability `v` and otherwise outputs a distinguished erasure symbol has conditional explained variance exactly `v c^2/(1-a^2)`. Thus it dominates the original channel in explained square loss for every prior and every admissible side information. This is a comparison of quadratic information, not an assertion that the Gaussian channel is simulated from erasure at rate `v`.

The reveal probability is optimal for this uniform comparison: with an unbiased prior and `F=Q`, equality in ER2 gives explained variance `v`. Any smaller erasure reveal probability fails that case.

For completeness, convexity of `z/(1-a^2z)` also gives

\[
\frac{v c^2}{1-a^2v}\le
c^2E_*\frac{r^2}{1-a^2r^2}.
\tag{ER3}
\]

The lower side is the explained variance of a binary symmetric channel of reliability `\sqrt v`. Hence the BSC/actual-channel/erasure sandwich holds directly for this same conditional square-loss criterion.

## Tensorization with correlated hidden inputs

Let `(Q_i)_{i\in I}` be any finite correlated binary vector and let `F` be any square-integrable latent variable. Given this latent system, the coordinate channel noises are independent. Replace one coordinate channel at a time by the erasure channel of reveal probability `v_i`. At the replacement step, take `W` to contain *all other coordinate outputs*, including previously replaced erasures.

The current channel is conditionally independent of `(F,W)` given its own input `Q_i`, regardless of correlations among the hidden inputs. The law of `(F,W)` is unchanged by replacing the current channel. The total-variance decomposition and ER2 therefore prove that every replacement increases the explained variance. Iteration gives

\[
\boxed{
\operatorname{Var}(E[F\mid Y_I])
\le E_J\operatorname{Var}(E[F\mid Q_J]),
\qquad
P(i\in J)=v_i\text{ independently}.
}
\tag{ER4}
\]

The revealed set `J` is independent of the original latent system. Observing erasure symbols means that `J` itself is observed, so the right side is exactly the explained variance of `(J,Q_J)`. The same proof permits arbitrary external side information present in every experiment. It also proves the tensorized lower BSC comparison from ER3, although that comparison is not needed below.

## Application to the unchanged Ising source

Keep the original critical free state, independent replicas `σ,τ`, source `X=\sum_xw_xσ_x`, `w_x≥0`, variance `C=EX^2`, overlaps `q_i=σ_iτ_i`, and actual Gaussian experiment

\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i.
\]

Let

\[
\Psi_X(J)=\operatorname{Var}\left(E[X^2/C\mid q_J]\right).
\tag{ER5}
\]

ER4 applied directly to `F=X^2/C` yields

\[
\boxed{
\operatorname{Var}(m_t)\le E_{J_t}\Psi_X(J_t),
\qquad P(i\in J_t)=v(tu_i^2),
}
\tag{ER6}
\]

where `v(s)` is the posterior-mean square for one unbiased binary Gaussian channel at signal-to-noise ratio `s`. All conditional expectations in ER5 belong to the original two-replica law. The exact revealed posterior, including its normalization, has not been replaced by a product prior or a pair-Ising law.

The elementary binary filtering equation `dr=(1-r^2)dW` gives

\[
v'(s)=E(1-r^2)^2\le1-v(s),\qquad v(0)=0.
\]

Therefore

\[
v(s)\le1-e^{-s}\le\min(s,1).
\tag{ER7}
\]

The set function `\Psi_X` is increasing under inclusion because conditional expectation is an orthogonal projection. ER6 remains true if the reveal probabilities are increased to `1-e^{-tu_i^2}`, or, for `tu_i^2≤1`, to `tu_i^2`. Independent exponential reveal clocks with rates `u_i^2` are thus an available geometric upper experiment. No size-dependent cost appears in the channel comparison.

By global flip of only the first replica, `X^2` is unchanged while all `q_i` change sign. Thus `\Psi_X(\varnothing)=\Psi_X(\{i\})=0` for every vertex. The first nonzero reveal contribution is a two-site effect.

## Exact two-site response

For distinct `i,j`, write

\[
h=G_{ij}^2,\qquad
c_{ij}=\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j),
\qquad a_i=g_i^2/C.
\]

The actual pair law is `P(q_i=s,q_j=t)=(1+h st)/4`. Its exact even-source posterior is

\[
E[X^2/C\mid q_i,q_j]-1
=\frac{c_{ij}q_iq_j}{1+h q_iq_j},
\]

and hence

\[
\boxed{\Psi_X(\{i,j\})=\frac{c_{ij}^2}{1-G_{ij}^4}.}
\tag{ER8}
\]

If a finite model has perfectly identified vertices, the formula is understood after identifying them or by continuity; the cubic finite-temperature model below has a uniform strict denominator.

Original-model GKS and the ordinary Lebowitz four-point inequality, already used in frozen GA17, give

\[
0\le c_{ij}\le2G_{ij}\sqrt{a_i a_j}.
\tag{ER9}
\]

For the cubic nearest-neighbor model at finite `β_c`, the one-spin DLR equation gives, for every `i\ne j`,

\[
G_{ij}=E[\sigma_j\tanh(\beta_c\sum_{k\sim i}\sigma_k)]
\le\gamma:=\tanh(6\beta_c)<1.
\tag{ER10}
\]

This estimate is valid in the prescribed infinite state and in every finite free approximation. Therefore the weighted pair coefficient is uniformly controlled by the original allocation signal:

\[
\begin{aligned}
\sum_{i<j}u_i^2u_j^2\Psi_X(\{i,j\})
&\le\frac{4}{1-\gamma^4}\sum_{i<j}u_i^2u_j^2G_{ij}^2a_i a_j\\
&\le\frac{2}{1-\gamma^4}(ua)^TM(ua)\\
&\le\frac{2}{1-\gamma^4}A,
\end{aligned}
\tag{ER11}
\]

under `M=D_u(G\circ G)D_u\preceq I` and `A=\sum_i u_i^2a_i^2`.

At a *fixed finite* observation set, `v(tu_i^2)=tu_i^2+O(t^2)`, so

\[
E_{J_t}\Psi_X(J_t)
=t^2\sum_{i<j}u_i^2u_j^2\Psi_X(\{i,j\})+O_I(t^3).
\tag{ER12}
\]

ER11 controls the quadratic coefficient uniformly. ER12 supplies no uniform remainder when `I` grows. Neither ER11 nor a small probability for any individually prescribed cycle permits discarding the contribution of the many possible larger revealed sets.

## Exact FK bipartite graph formula

This section is a finite free-volume identity. Draw independent FK configurations `ω,ω'` of the two original Ising replicas. Conditional on them, assign independent fair signs `ε_C` and `ζ_D` to their respective clusters. Write `W_C=\sum_{x\in C}w_x`, so `X=\sum_CW_Cε_C`.

For a deterministic revealed set `J`, form a bipartite multigraph `H_J(ω,ω')`: the left vertices are first-replica FK clusters, the right vertices are second-replica FK clusters, and every `i\in J` is an edge between the two clusters containing `i`. Edge labels satisfy `q_i=ε_{C(i)}ζ_{D(i)}`. Let `r(H)=|V(H)|-k(H)` and `\ell(H)=|J|-r(H)`; isolated vertices can be included since they cancel in `|V|-k`.

Conditional on the pair of FK configurations, the exact revealed-overlap likelihood is

\[
P(q_J\mid\omega,\omega')
=2^{-r(H)}\mathbf1\{\text{product of edge labels on every cycle is }+1\}.
\tag{ER13}
\]

Indeed the edge-sign map over `\mathbb F_2` has rank `r(H)`, kernel consisting of an independent simultaneous vertex-sign flip in each connected component, and image specified by the cycle constraints. Relative to fair independent edge labels the density is

\[
L_H(q)=2^{\ell(H)}\mathbf1\{q\text{ satisfies every cycle constraint}\}.
\tag{ER14}
\]

For compatible labels, conditioning on `q_J` leaves one independent fair vertex sign per connected component of `H`. If two left vertices `C,C'` are in the same component, their sign product is the product `q_{P(C,C')}` along any connecting path; cycle consistency makes the product path-independent. If they are in distinct components, its conditional expectation is zero. Thus

\[
E[X^2\mid\omega,\omega',q_J]
=\sum_CW_C^2
+2\sum_{\substack{C<C'\\C\leftrightarrow C'\text{ in }H}}
 W_CW_{C'}q_{P(C,C')}.
\tag{ER15}
\]

Keeping the exact partition-pair posterior gives

\[
E[X^2/C\mid q_J]
=\frac{E_{\omega,\omega'}[L_H(q)\{\sum_CW_C^2+2\sum_{C<C':C\leftrightarrow C'}W_CW_{C'}q_{P(C,C')}\}]}{C\,E_{\omega,\omega'}L_H(q)}.
\tag{ER16}
\]

This is a geometric counterpart of the exact Walsh numerator/denominator, not a removal of the denominator by an unproved estimate. A forest has `L_H=1`, so its revealed labels carry no conditional information about the fixed cluster graph. Nevertheless, ER15 still has open-path terms joining distinct left clusters. Those paths have even length at least two. The odd source `XX'` analogously uses paths joining opposite sides, beginning at length one. Consequently controlling only the cycle-dependent reweighting would not control the full even response. Both the open-path source term and the cycle-dependent geometry feedback must be paid in a collective argument.

The identities can be proved in finite volumes before any thermodynamic passage; ER1–ER12 need no FK limit and already apply directly to the actual infinite state for fixed finite observations and fixed summable sources. A uniform infinite-volume cluster-graph statement is not claimed here without paying its limit separately.

## A sufficient source-weighted path and cycle budget

The FK formula yields a proved geometric upper bound, with a precise remaining condition rather than an omitted denominator. Define the normalized cluster mass

\[
\rho(\omega)=C^{-1}\sum_C W_C^2,\qquad E\rho=1.
\]

For a fixed revealed set `J`, let `B_J` be the event that `H_J(\omega,\omega')` has a cycle, `b_J=P(B_J)`, and `Z=\rho-1`. Define

\[
\begin{aligned}
P_X(J)&=\frac4{C^2}E_{\omega,\omega'}
\sum_{C<C'}W_C^2W_{C'}^2\mathbf1\{C\leftrightarrow C'\text{ in }H_J\},\\
K_X(J)&=\min\left\{E Z^2,
E[Z^2\mathbf1_{B_J}]
+\frac{(E[Z\mathbf1_{B_J}])^2}{1-b_J}\right\}.
\end{aligned}
\tag{ER17}
\]

At `b_J=1` use only the first branch in the minimum. Then

\[
\boxed{\sqrt{\Psi_X(J)}\le\sqrt{P_X(J)}+\sqrt{K_X(J)}.}
\tag{ER18}
\]

Proof: split ER16 into `E[\rho-1\mid q_J]` and the conditional expectation of the open-path sum divided by `C`. Given the FK configurations, the path products are `ε_Cε_{C'}`. Distinct unordered pairs of left clusters are orthogonal under the independent cluster signs. Hence the squared `L^2` norm of that sum before projection is exactly `P_X(J)`; conditional projection cannot enlarge it.

For the geometry term, adding the indicator `B_J` to the observed data can only enlarge its explained variance. On `B_J^c`, the graph is a forest and its entire edge-label vector is fair product independently of the pair of FK configurations. Consequently `E[Z\mid q_J,B_J^c]=E[Z\mid B_J^c]`. On `B_J`, conditional Jensen bounds the squared response by `E[Z^2\mid B_J]`. Since `EZ=0`, these two contributions give exactly the second branch of `K_X(J)`. The first branch is the usual unconditional projection bound. The triangle inequality proves ER18.

For an independent random reveal set of any specified probabilities, Minkowski and ER6 now give

\[
\boxed{
\sqrt{\operatorname{Var}(m_t)}
\le\sqrt{E_J P_X(J)}+\sqrt{E_J K_X(J)}.
}
\tag{ER19}
\]

Thus the two concrete original-FK estimates

\[
E_JP_{X_R}(J)\le L_Pt^2A_R,
\qquad E_JK_{X_R}(J)\le L_Kt^2A_R
\tag{ER20}
\]

would prove the desired even-response bound with constant `(\sqrt{L_P}+\sqrt{L_K})^2`. This is a sufficient geometric criterion. ER20 is not proved for the critical dense observation class. In fact a crude requirement that *no* microscopic cycle occurs is unlikely to survive dense macroscopic observation. The weighted geometry term in ER17 records that problem explicitly and must be improved or estimated using source dependence; a small unweighted pair coefficient is insufficient. The open-path term separately shows why paying cycle reweighting alone cannot finish the argument.

## Uniform finite-energy cavity denominator

One local normalization issue in an exact reveal process is fully paid in the original cubic model. For any `i` not yet revealed and any previous overlap record `q_J`, condition first on all spins except `σ_i,τ_i`. The two remaining spins are independent under the original replicas, each has conditional mean of magnitude at most `\gamma=\tanh(6\beta_c)`, and the overlap record does not involve them. Therefore

\[
|E[q_i\mid q_J]|\le\gamma^2,
\qquad \operatorname{Var}(q_i\mid q_J)\ge\nu:=1-\gamma^4>0.
\tag{ER21}
\]

This persists for every finite free volume and the actual infinite critical state. It concerns an unrevealed site; the variance at an already revealed site is of course zero.

For independent exponential reveal times of rates `u_i^2`, let `J_s` be the revealed set and `F=X^2/C`. The conditional-expectation martingale has the exact quadratic-variation identity

\[
\operatorname{Var}(E[F\mid J_t,q_{J_t}])
=\int_0^t E\sum_{i\notin J_s}u_i^2
\frac{\operatorname{Cov}(F,q_i\mid q_{J_s})^2}
     {\operatorname{Var}(q_i\mid q_{J_s})}\,ds.
\tag{ER22}
\]

Indeed an unrevealed coordinate has exponential hazard `u_i^2`; the conditional jump's squared expectation is binary regression's `Cov^2/Var`. The reveal times and the absence of a reveal carry no spin information because their rates are deterministic. ER21 bounds every denominator in ER22 by the same `\nu`. It does not bound the surviving conditional covariances. A sufficient alternative budget is therefore

\[
E\sum_{i\notin J_s}u_i^2
\operatorname{Cov}(F,q_i\mid q_{J_s})^2
\le K s A_R\quad(0\le s\le t_0),
\tag{ER23}
\]

which would imply the Gaussian bound `\operatorname{Var}(m_t)≤K t^2A_R/(2\nu)` using ER6–ER7. ER23 remains an explicitly unpaid conditional-response estimate, not a consequence of finite energy.

## Two-sided comparison in the original cubic model

The finite-energy input ER21 gives more than a denominator in the reveal martingale. It supplies a reverse channel comparison for the original model, uniformly even when the observed spin covariance has a growing collective eigenvalue.

Let \(W\) consist of any mixture of Gaussian observations and exact erasure/reveal outputs at sites other than \(i\). Given all original spins except \(\sigma_i,\tau_i\), these outputs involve only the conditioned spins and independent noise. The two remaining conditional one-spin laws are the original independent replica cavity laws. Thus the same proof as ER21 gives

\[
|a(W)|:=|E[q_i\mid W]|\le\gamma^2,\qquad
1-a(W)^2\ge\nu:=1-\gamma^4,
\quad \gamma=\tanh(6\beta_c).
\tag{ER24}
\]

This is a base-law statement. Conditioning additionally on a source-biased law is neither done nor required.

For a channel at strength \(s\), divide the exact explained variance in ER2 by the full-reveal variance \(c^2/(1-a^2)\). The ratio is

\[
Q_s(a)=(1-a^2)E_*\frac{r^2}{1-a^2r^2}.
\tag{ER25}
\]

For fixed \(z\in[0,1]\), the function \((1-b)z/(1-bz)\) decreases with \(b\). Using \(a^2\le\gamma^4=1-\nu\), and then convexity of \(z/(1-(1-\nu)z)\), proves

\[
\boxed{
\underline p(s):=\frac{\nu v(s)}{1-(1-\nu)v(s)}
\le Q_s(a)\le v(s)=:\overline p(s).
}
\tag{ER26}
\]

The upper inequality is ER2. The lower bound also covers a zero covariance \(c\) by continuity; no division by a random source covariance is needed in its actual application. The denominator in ER26 is at least \(\nu\).

Replace coordinate channels successively, now using ER24 at every step. The law of the side information is unchanged by replacing the current channel, and ER24 applies throughout both replacement sequences. For every square-integrable original latent \(F\),

\[
\boxed{
V_F^{\mathrm E}(\underline p(tu_i^2):i\in I)
\le \operatorname{Var}(E[F\mid Y(t)])
\le V_F^{\mathrm E}(\overline p(tu_i^2):i\in I),
}
\tag{ER27}
\]
where
\[
V_F^{\mathrm E}(p):=E_J\operatorname{Var}(E[F\mid q_J]),
\qquad P(i\in J)=p_i
\]
uses independent reveal indicators and the unchanged original overlap law. This reverse comparison is particular to the paid bounded-cavity class. It is not an erasure less-noisy theorem over unrestricted biased priors.

The scalar linear estimator of an unbiased bit from \(\sqrt{s}q+Z\) gives \(v(s)\ge s/(1+s)\). Combining it with ER7 and ER26 yields the explicit probability bounds

\[
\frac{\nu s}{1+\nu s}\le\underline p(s)
\le\overline p(s)\le1-e^{-s}\le s.
\tag{ER28}
\]

Under the allocation condition \(u_i\le1\), define, for \(0\le t\le1\),

\[
\mathcal V_F(t)
:=V_F^{\mathrm E}((tu_i^2)_i),\qquad
c_\beta:=\frac{\nu}{1+\nu}>0.
\]
Monotonicity in each reveal probability and ER27 give

\[
\boxed{
\mathcal V_F(c_\beta t)
\le\operatorname{Var}(E[F\mid Y(t)])
\le\mathcal V_F(t),\qquad 0\le t\le1.
}
\tag{ER29}
\]

All constants depend only on the fixed original coupling, not on the number of observations, the source amplitude, or the collective covariance mode.

### The physical deficit obeys the same order

The comparison also controls the physically signed combination, not merely its two separate squared responses. Retain the original allocation densities from GA2,

\[
\mathfrak f(q)=\frac2C E[((X+X')/2)^2\mid q],
\qquad
\mathfrak g(q)=\frac2C E[((X-X')/2)^2\mid q].
\]
They have mean one; \(\mathfrak f\) is increasing and \(\mathfrak g\) decreasing in the allocation order. Their original physical identity and pinned/field-tilted FKG property are the adopted GA inputs.

For any common output \(O\), put
\[
D(O)=1-E[E(\mathfrak f\mid O)E(\mathfrak g\mid O)].
\]
At a single-coordinate replacement with the other outputs \(W\) fixed, set
\(c_f=\operatorname{Cov}(\mathfrak f,q_i\mid W)\) and
\(c_g=\operatorname{Cov}(\mathfrak g,q_i\mid W)\).
The mixed-output posterior is an external-field tilt of the actual allocation law with some coordinates fixed. It is FKG, so \(c_f\ge0\) and \(c_g\le0\). Binary regression gives exactly
\[
D(W,Y_i)-D(W)
=E_W\left[-c_f c_g E_*\frac{r^2}{1-a^2r^2}\right].
\]
For erasure/reveal probability \(p\), the same expression has coefficient \(p/(1-a^2)\). The sign of \(-c_f c_g\) therefore licenses both comparisons in ER26. Tensorizing proves

\[
\boxed{
D^{\mathrm E}(\underline p(tu_i^2))
\le\delta_t^{\mathrm G}
\le D^{\mathrm E}(\overline p(tu_i^2))
\le\delta_X.
}
\tag{ER30}
\]

Here \(\delta_t^{\mathrm G}=E r_t^2-\operatorname{Var}(m_t)\) is precisely GA7, and \(D^{\mathrm E}\) is the exact reveal deficit with its set also observed. Its upper bound by the original \(\delta_X\) follows from conditional FKG as in GA9. The same proof gives
\(\mathcal D(c_\beta t)\le\delta_t^{\mathrm G}\le\mathcal D(t)\le\delta_X\)
for \(\mathcal D(t)=D^{\mathrm E}((tu_i^2)_i)\), \(0\le t\le1\).
The sign argument is essential: the variance comparison by itself would not allow subtraction of two separate bounds.

### Consequence for the remaining collective estimate

Apply ER29 to \(F=X_R^2/C_R\). A uniform Gaussian estimate
\[
\operatorname{Var}(m_{R,t})\le L t^2A_R
\qquad(0\le t\le t_0\le1)
\]
implies the genuinely revealed bound
\[
\mathcal V_{X_R^2/C_R}(s)
\le \frac{L}{c_\beta^2}s^2A_R
\qquad(0\le s\le c_\beta t_0).
\tag{ER31}
\]
Conversely, a uniform revealed bound on \([0,t_0]\) implies the Gaussian bound with the same constant on that interval. Thus the two positive-time even-response problems are equivalent up to fixed constants and a fixed time rescaling in the original cubic model. A growing observation set does not create a loss in this comparison.

This result removes the need to obtain a global weak-core likelihood lower bound merely to move between the two experiments. It does not bound the surviving conditional covariances in ER23, the open-path term in ER20, or the source-dependent cycle feedback. The exact optimized signal and its compact-source geometry are paid separately in [overlap-signal-13.md](overlap-signal-13.md).

## Optimized physical reveal budget

Use `f=mathfrak f` and `g=mathfrak g` for the original densities in this section.

Fix a finite observed set `I`, the unchanged Ising source `X`, and its allocation source densities `f,g` from QB. Let `K=G_I\circ G_I`. For a deterministic revealed set `J⊂I`, put

\[
\mathcal D_X(J)=1-E[E(f\mid q_J)E(g\mid q_J)].
\]

QB proves `0≤\mathcal D_X(J)≤\mathcal D_X(J')≤δ_X` whenever `J⊂J'`. Define the multilinear extension

\[
\mathfrak D_X(p)=E_{J\sim\mathrm{Bern}(p)}\mathcal D_X(J),
\qquad p\in[0,1]^I.
\tag{OC1}
\]

This retains the actual pinned allocation law for every `J`. Randomization of the query set is independent of the Ising replicas.

For a dimensionless budget `s>0`, define the independent-reveal capacity

\[
\mathcal R_X(s)=
\sup\left\{\mathfrak D_X(p):0≤p_i≤1,
\ K^{1/2}\operatorname{diag}(p)K^{1/2}\preceq sI\right\}.
\tag{OC2}
\]

For the actual Gaussian experiment, define

\[
\mathcal G_X(t)=
\sup_{d\in\mathcal A_K}
\left\{1-E[f_{t,d}g_{t,d}]\right\},
\qquad
\mathcal A_K=\{d≥0:K^{1/2}\operatorname{diag}(d)K^{1/2}\preceq I\},
\tag{OC3}
\]

where the Gaussian strengths are `u_i=\sqrt{d_i}`. Since `K_{ii}=1`, every feasible `d_i≤1`. The matrix constraint is equivalent to `D_{\sqrt d}KD_{\sqrt d}\preceq I`, including singular `K`, by equality of the nonzero singular spectra. Thus OC3 uses exactly the original allocation constraint.

### Comparison of optimized budget

The cavity parameter paid in ER24 is

\[
\nu=1-\tanh^4(6\beta_c)>0.
\]

For every admissible `d` and every finite `t>0`, the actual Gaussian physical deficit lies between the independent-reveal deficits of probabilities

\[
p_i^-\ge\frac{\nu t d_i}{1+\nu t d_i},
\qquad p_i^+\le1-e^{-td_i}\le td_i.
\tag{OC4}
\]

The two inequalities here refer to the physical product objective using FKG under each mixed Gaussian/pinned output. They are not obtained by subtracting two separate variance orders. The continuous-output, finite-energy and signed-product derivations are ER24--ER30 above.

It follows that

\[
\boxed{
\mathcal R_X\!\left(\frac{\nu t}{1+\nu t}\right)
\le\mathcal G_X(t)\le\mathcal R_X(t).
}
\tag{OC5}
\]

For the upper bound, `p_i^+≤td_i` gives its feasibility for the reveal budget `t`; monotonicity in reveal probabilities and OC4 apply.

For the lower bound put `s=\nu t/(1+\nu t)<1`. Every feasible `p` in OC2 has `p_i≤s`, because the constraint implies the equivalent `D_{\sqrt p}KD_{\sqrt p}\preceq sI`. Thus `d=p/s` lies in `\mathcal A_K`. Since `d_i≤1`,

\[
\frac{\nu t d_i}{1+\nu t d_i}
\ge\frac{\nu t}{1+\nu t}d_i=p_i.
\]

Use OC4 and monotonicity to dominate the objective at every such `p`, then take the supremum. Compactness of the finite spectrahedron guarantees that the maxima exist, but attainment is not needed for the inequality.

Equivalently, for every `0<s<1`,

\[
\boxed{\mathcal R_X(s)
\le\mathcal G_X\!\left(\frac{s}{\nu(1-s)}\right).}
\tag{OC6}
\]

This supplies a uniform conversion of any successful *independent random-reveal physical certificate at a strictly subunit spectral budget* into a Gaussian certificate. Conversely every successful Gaussian certificate at fixed time yields an independent-reveal physical certificate at a fixed spectral budget. The constants are independent of source scale and observed-set size.

The subunit qualification in OC6 is material. A certificate known only at full noiseless reveal budget or only as `s↑1` with a scale-dependent approach is not automatically a bounded-time Gaussian certificate. A statement that one can always rescale an arbitrary positive reveal certificate down to `s<1` would require an additional response estimate.

### Relation to the initial signal

The singleton identity in QB is `\mathcal D_X(\{i\})=a_i^2`, where `a_i=(EXσ_i)^2/C`. At a fixed finite observation set,

\[
\mathfrak D_X(sd)
=s\sum_i d_i a_i^2+O_I(s^2),
\tag{OC7}
\]

uniformly on the compact feasible set `\mathcal A_K`. Therefore

\[
\boxed{
\lim_{s\downarrow0}\frac{\mathcal R_X(s)}s
=\sup_{d\in\mathcal A_K}\sum_i d_i a_i^2=:A_X^*.
}
\tag{OC8}
\]

For `s≤1`, the feasible `p` in OC2 are exactly `p=sd` with `d∈\mathcal A_K`, justifying the uniform expansion and supremum passage. The exact variational characterization of `A_X^*` is [overlap-signal-13.md](overlap-signal-13.md), SG3--SG13.

OC8 has the same fixed-experiment quantifier as the Gaussian zero-time expansion in GA. The response need not remain linear uniformly over a sequence of growing critical observation sets. Neither monotonicity of `\mathcal R_X` nor its boundedness by `δ_X≤1` supplies a uniform positive value from a positive derivative at zero.

### Exact sensitivity and unresolved sign

For a vertex `i` and `J⊂I\setminus\{i\}`, binary regression gives the nonnegative exact increment

\[
\mathcal D_X(J\cup\{i\})-\mathcal D_X(J)
=-E\frac{\operatorname{Cov}(f,q_i\mid q_J)
               \operatorname{Cov}(g,q_i\mid q_J)}
              {\operatorname{Var}(q_i\mid q_J)}\ge0.
\tag{OC9}
\]

Thus

\[
\partial_{p_i}\mathfrak D_X(p)
=E_{J\subset I\setminus\{i\}}
[\mathcal D_X(J\cup\{i\})-\mathcal D_X(J)]≥0.
\tag{OC10}
\]

The second mixed difference need not have a proved sign. Consequently no concavity, submodularity, or lower linear interpolation in the budget is asserted. In particular the positive first derivative in OC8 cannot be integrated to a fixed positive time without further information on the actual conditional source covariance products in OC9.

### Scope of the optimization

This is the optimized-form consequence of ER24--ER30, beyond QB's single specified query sequence. It reduces the Gaussian mechanism to a concrete spectral-budget random-reveal optimization with the same physical contrast and unchanged source. It does not prove a positive macroscopic value of that optimization. The explicit FK path/cycle budget ER17--ER20 and the conditional covariance product OC9 remain possible routes to such a theorem.

## Remaining estimate

The desired next theorem is now a concrete random-reveal estimate

\[
E_{J_t}\Psi_{X_R}(J_t)\le L t^2 A_R
\]

at a fixed positive time window, uniformly for a specified genuine collective observation family. ER6 would then pay the Gaussian even response with the same `L`. The argument has removed dependence on a global pointwise weak-core density comparison, but it has not established this geometric bound. The pair coefficient ER11 is insufficient to justify it. A nonzero `A_R` and then a strictly positive odd-minus-even difference remain distinct obligations. No original field tightness, fixed pure-power normalization, full-sequence law, or Möbius covariance follows from this note.

