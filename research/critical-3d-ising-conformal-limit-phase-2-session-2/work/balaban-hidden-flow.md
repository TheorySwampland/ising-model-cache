# Enlarging the hidden graph and iterating scalar decimation

Date: 2026-10-28 (America/Los_Angeles). Continuation after main `c394e0d3`. The root guide and complete unit `ENTRY.md` were reread. This note advances the hidden-graph integration beyond the fixed separator network. It gives an explicit finite certificate for a larger hidden set, and a separate periodic-decimation theorem using specified published current-surgery and sharpness inputs.

## 1. Outcome and distinction of the two results

There are two advances with different quantitative scopes.

1. Starting with the period-three separator, one can eliminate **four more of the eight interior spins per cell**, leaving a four-spin block variable. A finite-memory walk certificate proves the enlarged hidden graph is uniformly massive at the actual `beta_c`, with explicit constants. This needs only the already accepted `tanh(beta_c)<1/4`, the high-temperature path bound, and Ding--Song--Sun.
2. For **every fixed integer period L>=2**, retain only the spins on `L Z^3` and eliminate their complement. The resulting hidden graph is strictly subcritical at the original model's `beta_c`. Its arbitrary-field conditional covariance has exponential tails, uniformly over all retained records. This gives an exact exponentially local one-spin effective law after every finite repeated decimation. The constants depend on the accumulated period.

The second statement is not obtained by applying Aizenman--Grimmett's translation-invariant critical-point theorem to a periodic graph. Instead, Section 4 uses their earlier local current-surgery comparison, whose weight argument works with bounded inhomogeneous positive bonds; it then derives the periodic critical gap by a finite-box differential comparison. Periodic sharpness is explicitly supplied by Aizenman--Barsky--Fernandez, Section 5.2.

The second statement removes the old restriction that all eliminated spins remain in one fixed massive separator. It does not produce period-uniform mass, a contraction of the strong coarse action, critical exponent control, or a conformal limit. Section 7 proves why a period-independent susceptibility bound cannot hold.

## 2. An explicitly certified second integration

Let

\[
 T=\{(1,1,1),(1,2,2),(2,1,2),(2,2,1)\},\qquad
 V_* = T+3\mathbb Z^3,\qquad A_* =\mathbb Z^3\setminus V_*.
\tag{HF1}
\]

The old separator `Sigma_3` is contained in `A_*`. The additional hidden residues are `(1,1,2)`, `(1,2,1)`, `(2,1,1)`, and `(2,2,2)`. They may be integrated in any order. The final hidden set contains 23 of the 27 original sites per period cell. The retained four original spins form a block variable with 16 possible values; no nonlinear scalar summary is imposed.

On every finite subgraph `D subset A_*`, all couplings `0<=J_e<=beta_c`, and every finite real field vector `b`, the following bounds hold:

\[
 \boxed{
 \begin{aligned}
 0&\le C_{D,J,b}(x,y)\le G_{D,J,0}(x,y),\\
 \sup_x\sum_yG_{D,J,0}(x,y)&<70000,\\
 \sup_x\sum_{y:d_D(x,y)\ge r}G_{D,J,0}(x,y)
       &\le70000\left(\frac{399}{400}\right)^r,
       \qquad r\ge1.
 \end{aligned}}
\tag{HF2}
\]

The constants are deliberately loose. The distance can be that of the potential graph on `D`; using ambient lattice distance only weakens the tail statement. Missing edges, arbitrary shapes, and further reductions of bonds are allowed.

### 2.1 The finite-memory majorant

A state consists of the current vertex residue modulo three and the last five directed nearest-neighbor steps of a walk. These five steps must have six distinct actual lattice vertices, all in `A_*`. A transition appends a step avoiding all six remembered vertices, then forgets the oldest step. Thus a transition cannot immediately reverse or close a four- or six-cycle. It can revisit a more distant part of the walk, so it majorizes every self-avoiding path.

Actual lattice positions are used to test repetition. Distinct vertices with the same residue modulo three are not identified for this test. Let `B` be the nonnegative integer transition matrix. The full state set has 32010 elements and 125946 directed transitions.

The [integer certificate](hidden-flow-certificate.py) constructs that finite set and checks the positive integer vector

\[
 v=\sum_{k=0}^{40}4^{40-k}B^k\mathbf1
\tag{HF3}
\]

against every transition row. It obtains

\[
 \boxed{
 100Bv<399v,\qquad
 \max v\le47\min v,
 \qquad
 \min_\omega[399v_\omega-100(Bv)_\omega]
 =10079661528057611239910171>0.
 }
\tag{HF4}
\]

These are exact integer inequalities. A numerical exploration suggested the graph and memory length, but no eigenvalue approximation or estimated critical temperature is used in the certificate or conclusion.

For `n>=5`, there are at most `6*5^4` possible initial five-step histories. Positive weighted iteration of (HF4) therefore bounds the number of allowed `n`-step walks from any site by

\[
 N_n(x)\le(6\cdot5^4)\,47\left(\frac{399}{100}\right)^{n-5}.
\tag{HF5}
\]

For `1<=n<=4`, use `N_n(x)<=6*5^(n-1)`. These counts also majorize self-avoiding paths in every allowed finite subgraph.

### 2.2 From the certificate to covariance

The zero-field high-temperature expansion gives the already used positive path inequality

\[
 G_{D,J,0}(x,y)
 \le\sum_{\gamma:x\to y\ \mathrm{simple}}
           \prod_{e\in\gamma}\tanh J_e.
\]

With the accepted `tanh(beta_c)<1/4`, the large-length path series is bounded by

\[
 \frac{6\cdot5^4}{4^5}\,47
 \sum_{n\ge r}\left(\frac{399}{400}\right)^{n-5},
 \qquad r\ge5.
\tag{HF6}
\]

The certificate checks with exact fractions that its prefactor after extracting `(399/400)^r` is less than 70000. Adding the diagonal and the four shorter-length bounds still gives a row sum below 70000. The same constant covers `1<=r<=4`; those four rational comparisons are also checked explicitly. Ding--Song--Sun's arbitrary-real-field entrywise comparison supplies the first line of (HF2). FKG supplies covariance nonnegativity.

Consequently all complete-action and source-composition results in [balaban-interface-locality.md](balaban-interface-locality.md) and [balaban-source-composition.md](balaban-source-composition.md) apply to this strictly larger hidden set. Every intermediate addition of one of the four extra residues has the same final-set constants, by graph domination. This is an actual second integration of original spins, with generated interactions kept through the latent pair-graph representation.

The certificate was run with `UV_CACHE_DIR=/tmp/ising-phase2-uv uv run --offline python work/hidden-flow-certificate.py`, using the unit directory as the conceptual working directory. It uses only standard-library integer and rational arithmetic. It is a finite part of the derivation, not an independent mathematical audit.

## 3. Why the qualitative periodic theorem uses another mechanism

Keeping only one spin per period-three cell leaves a much denser hidden graph. The finite-memory path majorants explored here do not pay that graph at the available upper bound on `tanh(beta_c)`. Failure of such a majorant is not evidence of an actual hidden phase transition at `beta_c`.

The relevant original-model fact is stronger than a numerical upper bound on `beta_c`: reducing a relatively dense family of positive bonds moves the transition. The following argument pays the needed periodic version while keeping track of where translation invariance enters the published inputs.

The first adopted input is the **local geometric current-surgery assertion** in Aizenman--Grimmett, [*Strict monotonicity for critical points in percolation and ferromagnetic models*](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf), Section 4, pages 832--834, leading to equation (4.7). The paper states that geometric assertion without its full combinatorial proof. It is an explicit published input here, not a new independently certified geometric result. The complete Section 4 and the theorem's translation-invariance assumptions were read.

The second adopted input is periodic sharpness from Aizenman--Barsky--Fernandez, [*The phase transition in a general class of Ising-type models is sharp*](https://webspace.science.uu.nl/~ferna107/papers/_87_ABF_JSP.pdf), Section 5.2, pages 371--372, together with Theorem 1 and its finite-range exponential-decay consequence. That section explicitly includes periodic Hamiltonians. The relevant statements and the inhomogeneous scope were read. No transitive-graph theorem is silently assigned to a periodic graph.

## 4. Local response transport with bounded inhomogeneous couplings

Let `Lambda` be a sufficiently large cubic box, with plus spins outside and zero field inside. Let all nearest-neighbor dimensionless couplings satisfy

\[
 0<k_-\le K_e\le k_+<\infty.
\]

Only active edges, those meeting `Lambda`, occur in derivatives. If both endpoints are outside, the edge contributes only a constant and its derivative is zero. For the root magnetization write

\[
 m_\Lambda(K)=\langle\sigma_0\rangle^+_{\Lambda,K},
 \qquad D_e(K)=\partial_{K_e}m_\Lambda(K)\ge0.
\]

For two consecutive active nearest-neighbor edges `e,f` with a common endpoint inside `Lambda`, the local Aizenman--Grimmett surgery yields a constant `g=g(k_-,k_+)>=1` such that

\[
 \boxed{D_e(K)\le g D_f(K).}
\tag{HF7}
\]

The constant is independent of the box, the common endpoint, and the inhomogeneous choices of the `K_e` in the displayed interval. The finite exceptions near the marked root and the plus boundary are included in the finite-volume local comparison. We use it only through interior common endpoints; no step of the argument compares a nonzero derivative with an edge lying entirely outside the box.

Here is the weight adaptation, which is the only change needed from the published local comparison. The positive double-current formula for `D_e` has two separated clusters, one reaching the root and one the plus boundary. The published local surgery changes the local bond insertion from `e` to `f`, preserves these external connections, and uses a bounded set of nearest-neighbor bonds. Its geometry is independent of their numerical couplings. Erase the local current values on this fixed set, summing all erased values. If the set has at most `M` bonds, this costs at most `exp(2M k_+)` for two currents. The newly inserted values are 0, 1, or 2, and every nonzero inserted local factor is at least

\[
 a_- =\min\{1,k_-,k_-^2/2\}>0.
\]

The finite list of local routing types contributes a finite multiplicity `Q`. Thus one may use a constant of the form

\[
 g\le Q\exp(2M k_+)a_-^{-2M},
\tag{HF8}
\]

after enlarging `M,Q` to cover the root and boundary cases. The geometric surgery is the adopted assertion; the passage to arbitrary bounded `K_e` follows because only these minimum and maximum local weights enter. In particular no equality between couplings at translated edges is used here. The original paper distinguishes independently varied `J_(x,y)` from translation-invariant `J_z` before its local formula; translation invariance is used in its later summation into a theorem about the latter variables.

This proof also explains why erasing unbounded current values causes no hidden multiplicity problem: those values are summed at the exponential cost just displayed. Only finitely many local routing types remain. The current insertion is a magnetization derivative with plus boundary. We do not infer a comparison for arbitrary signed observables or arbitrary two-point derivatives from (HF7).

## 5. A strict critical gap for a periodic weak-edge model

Fix an integer `L>=2`. Let `F_L` be the set of all nearest-neighbor edges incident to a vertex of `L Z^3`. Define periodic physical bond strengths

\[
 j_e(s)=1-s\mathbf1_{\{e\in F_L\}},
 \qquad 0\le s\le\tfrac12,
 \qquad K_e=\beta j_e(s).
\tag{HF9}
\]

Use plus boxes `Lambda_n=[-nL,nL]^3 intersect Z^3`. Throughout this section restrict `beta` to `[beta_c/2,2 beta_c]`. Then all dimensionless couplings lie in `[beta_c/4,2 beta_c]`, so the same `g` from Section 4 applies for every `L,n,s`.

### 5.1 Transport every derivative to a weak edge

Every active edge has an endpoint `x` inside `Lambda_n`. Choose a nearest vertex `p` of `L Z^3` inside that box and a coordinate path from `x` to `p` staying inside. The path has at most `3L` steps. Choose an edge from `p` to a neighbor still inside the box. This final edge belongs to `F_L` and is active. Starting with the original edge, the resulting edge chain has at most `C_1(L+1)` links, each with a common endpoint inside the box.

Every weak edge selected this way receives at most `C_0(L+1)^3` original edges, since all their endpoints lie within a fixed multiple of `L` of it. The constants are absolute; choosing a deterministic tie-breaking rule suffices. Apply (HF7) along each chain and sum. With

\[
 C_L=C_0(L+1)^3 g^{C_1(L+1)}\ge1,
\]

one obtains the uniform finite-box inequality

\[
 \boxed{
 \sum_{e\ {m active}}D_e
 \le C_L\sum_{f\in F_L:\ f\ {m active}}D_f.
 }
\tag{HF10}
\]

This is where relative denseness is used. It is not a comparison between a homogeneous graph and the punctured graph at the same temperature by ordinary monotonicity alone.

### 5.2 A characteristic crossing the original critical temperature

Let `m_n(beta,s)` be the root plus magnetization. Finite differentiation and `j_e(s)<=1` give

\[
 \partial_\beta m_n=\sum_ej_e(s)D_e\le\sum_eD_e,
 \qquad
 -\partial_s m_n=\beta\sum_{f\in F_L}D_f.
\]

By (HF10), throughout the chosen compact parameter rectangle,

\[
 \boxed{
 -\partial_s m_n\ge\frac{\beta}{C_L}\partial_\beta m_n
 \ge\gamma_L\partial_\beta m_n,
 \qquad \gamma_L=\frac{\beta_c}{2C_L}>0.
 }
\tag{HF11}
\]

Choose `beta_-=beta_c-gamma_L/4` and follow `beta(s)=beta_-+gamma_L s` from `s=0` to `s=1/2`. This whole path stays in the allowed parameter rectangle. Along it,

\[
 \frac{d}{ds}m_n(\beta(s),s)
 =\gamma_L\partial_\beta m_n+\partial_s m_n\le0.
\]

At the final point `beta_+=beta_c+gamma_L/4`, therefore

\[
 m_n(\beta_+,1/2)\le m_n(\beta_-,0).
\]

Take the increasing-volume plus-state limit. The right side vanishes because `beta_-<beta_c` for the original homogeneous model. All positive-coupling periodic vertex types have the same transition, by the usual positive-path comparison of their means. Consequently

\[
 \boxed{
 \beta_c(j(1/2))\ge\beta_c+\frac{\beta_c}{8C_L}>\beta_c.
 }
\tag{HF12}
\]

The lower bound on this critical gap has the explicit geometric form `c(L+1)^(-3) exp[-C(L+1)]`, with constants depending on the adopted local surgery bound. Numerical values for those constants have not been extracted. This is a quantitative gap in inverse temperature; it is not an asserted bound on the correlation length as a function of that gap.

## 6. The punctured hidden graph and its exact scalar RG

Let

\[
 \Omega_L=\mathbb Z^3\setminus L\mathbb Z^3.
\]

Give its induced nearest-neighbor graph the original coupling `beta_c`. Equivalently, on the full lattice delete all edges in `F_L`; the spins on `L Z^3` then become isolated. This deleted graph is dominated by the periodic weak-edge graph `j(1/2)` of Section 5.

The actual inverse temperature `beta_c` lies strictly below the latter graph's critical point by (HF12). Periodic sharpness, in the exact scope of Aizenman--Barsky--Fernandez Section 5.2, gives finite susceptibility and exponential zero-field correlations. The finite number of vertex types makes their constants uniform over the starting vertex. Summing ambient lattice shells and slightly reducing the decay rate yields finite constants `chi_L>=1` and `xi_L>=1` such that, on every finite subgraph `A subset Omega_L`, after any bond reductions and at every real field `b`,

\[
 \boxed{
 \begin{aligned}
 0&\le C_{A,J,b}(x,y)\le G_{A,J,0}(x,y),\\
 \sup_x\sum_yG_{A,J,0}(x,y)&\le\chi_L,\\
 \sup_x\sum_{y:\ |x-y|_1\ge r}G_{A,J,0}(x,y)
       &\le\chi_L e^{-r/\xi_L},\qquad r\ge1.
 \end{aligned}}
\tag{HF13}
\]

Indeed ordinary zero-field GKS compares each finite hidden graph to the infinite weak-edge model, and Ding--Song--Sun then pays every real signed field on that finite hidden graph. The use of sharpness concerns a strictly subcritical periodic model, not the original critical model.

The distance in (HF13) is **ambient** lattice distance. No intrinsic-distance estimate on arbitrary punctured subgraphs is claimed. This suffices for all locality constructions: use induced intersections with ambient lattice balls when localizing a conditional observable. Omitted nearest-neighbor bonds then modify fields only at the ambient boundary, where (HF13) pays the same interpolation argument as (BIL7)--(BIL8).

### 6.1 Every retained record has a unique hidden kernel

Condition the original model on all spins in `L Z^3`. The hidden Hamiltonian is the original pair graph on `Omega_L` with real fields induced by those fixed spins. Altering an additional remote boundary changes the expectation of a fixed hidden spin by at most a constant times `chi_L exp[-r/xi_L]`, by field interpolation and (HF13). A monotone coupling between the extremal additional boundaries gives the same local convergence for any fixed finite observed set.

Thus every retained spin record has a unique infinite hidden Gibbs kernel, and finite local constructions converge uniformly over the record. For the prescribed original free critical state, DLR identifies this kernel with its conditional law almost surely. The uniform construction provides a local-continuity version for all records. The old worst-record obstruction for the different dimer map is not being contradicted.

For any finite hidden source `w`, the same row estimate gives

\[
 \log E_b\exp\left\{t\left(\sum_xw_x\sigma_x
                        -E_b\sum_xw_x\sigma_x\right)\right\}
 \le\frac{\chi_Lt^2}{2}\sum_xw_x^2.
\tag{HF14}
\]

The bound holds at arbitrary real backgrounds and every retained record. It is the same centered-source class as before, now for a hidden set containing all but one spin per `L^3` cell.

### 6.2 Complete scalar effective action

In finite volume the exact retained weight is

\[
 \exp\{H_{L\mathbb Z^3}(\eta)}
 Z_{\Omega_L\cap D}(b(\eta),J).
\tag{HF15}
\]

Apply the complete coupling-interpolation construction of [balaban-interface-locality.md](balaban-interface-locality.md), using ambient balls and (HF13). It gives all generated many-spin interactions with a finite exponential-diameter norm. After identifying `Lz` with a coarse site `z`, this is a scalar-spin Gibbs interaction with exponential range decay. Its constants can depend on `L`, but no retained field configuration is excluded.

This is an interaction representation of the original critical marginal. It need not be a nearest-neighbor Ising law, and its many-spin terms need not all have positive coefficients. The original marginal retains its inherited correlation inequalities at the law level; no corresponding coefficientwise assertion is used in the construction.

Let `D_L` denote the exact decimation retaining `L Z^3`, followed by relabelling. For integer factors `L,M`, direct summation of the original finite spin density gives

\[
 \boxed{D_M(D_L\mu)=D_{LM}\mu.}
\tag{HF16}
\]

For any finite sequence of factors, the cumulative hidden graph is `Omega_(product of factors)`. Equation (HF13) applies at that period, so the complete density can be recanonicalized in the same form (HF15). This proves that every finite repeated scalar decimation has an exponentially local full effective action. It removes the earlier requirement that the cumulative hidden union stay inside one fixed `Sigma_m`.

The exact conditional kernels and the multivariate source jet composition are likewise associative. Their estimates at the final stage use `chi_(product of factors)` and `xi_(product of factors)`. One must not replace these period-dependent constants by the initial-stage constants.

The geometric result concerns the density and its conditional integration. A comparison of the original continuum observable with a chosen **linear** source on the single retained spin per cell is proved separately in the lead's companion [balaban-scalar-decimation.md](balaban-scalar-decimation.md), with a flow-energy estimate independent of the hidden mass constants. The nonlinear conditional predictor controlled by (HF14) is already available without that further identification.

## 7. A real limitation: mass cannot remain uniform over the period

Suppose, contrary to the claim, that the zero-field susceptibility row bound in (HF13) could be replaced by one finite constant independent of `L`. Fix a finite radius `R`. For sufficiently large `L`, choose a site in the middle of a period cell whose distance from every retained hole in `L Z^3` exceeds `R`. The hidden graph then contains a translated ordinary cube of radius `R`.

GKS compares its covariance from below by that of the original critical Ising model on this free cube. The hypothetical uniform row bound would therefore imply

\[
 \sum_{y\in B_R}G^{\mathrm f}_{B_R,\beta_c}(0,y)\le C
 \qquad\text{for every }R.
\tag{HF17}
\]

Monotone convergence of the free boxes would give a finite susceptibility for the original infinite free critical state, contradicting the already adopted critical susceptibility divergence. Hence no uniform `chi` can cover all periods. In particular a single fixed microscopic mass class cannot describe an arbitrarily sparse retained lattice.

This does not negate (HF13), whose period is fixed before taking the hidden thermodynamic limit. It identifies the missing quantitative renormalization input: the growth of the hidden susceptibility, the hidden correlation length, and the strong local effective interaction under repeated coarsening. The critical gap (HF12) is not a bound on these quantities, and sharpness alone supplies no useful scale law for their dependence on `L`.

There is nevertheless a useful qualitative diagonal consequence. Since `chi_L` and `xi_L` are finite at every fixed period, choose nested periods `L_j=3^j` and a decreasing mesh threshold so slowly that, at the selected period `L(a)`,

\[
 L(a)+\chi_{L(a)}+\xi_{L(a)}\le a^{-1/4},
 \qquad L(a)\longrightarrow\infty.
\tag{HF18}
\]

This is an existence choice from the finite constants, not an explicit efficient rate. It can be made on the full mesh parameter by using successive intervals between decreasing thresholds. Then a hidden local-predictor radius `r(a)=C xi_(L(a)) log(1/a)` obeys `a r(a)->0`, while the centered pressure-normalized source error from (HF14) is at most

\[
 C_f\,b_a a^{-3/2}\sqrt{\chi_{L(a)}}
 \le C_f a^{5/8}\longrightarrow0,
 \qquad b_a=P^{-1}(a^3)\le C a^{9/4}.
\tag{HF19}
\]

The last normalizer estimate is the previously adopted actual pressure lower bound. This diagonal construction integrates out a fraction tending to one of the original spins, keeps local predictors microscopic on the continuum scale, and retains a vanishing conditional source error. It does not produce a period-uniform interaction norm or solve the strong-core flow. A quantitative fixed-point argument needs more than this diagonal existence statement.

## 8. Research implication and provenance

The explicit result (HF2) has a self-contained finite combinatorial certificate beyond the accepted critical-coupling and DSS inputs. It establishes an actual enlargement of the previously massive separator, with uniform constants through four further residue integrations.

The periodic result (HF13)--(HF16) uses a different mechanism. Its published geometric input is the local current-surgery assertion preceding Aizenman--Grimmett (4.7), whose proof is omitted in that paper. The bounded-inhomogeneous weight extension, the interior-edge transport, and the characteristic giving (HF12) are derived here. The final high-temperature implication uses the explicit periodic extension in Aizenman--Barsky--Fernandez Section 5.2. This division is part of the claim: no general periodic strict-monotonicity theorem is silently substituted for the actual argument.

The argument does not derive positive modes or a comparison for arbitrary two-point derivatives from the magnetization surgery. It obtains a genuine temperature gap first, then applies periodic sharpness, zero-field graph monotonicity, and the separately sourced arbitrary-field covariance theorem.

The density class now includes an exact one-original-spin coarse variable and every finite repeated decimation. The remaining task is quantitative critical flow of its strong local interaction, together with the original fixed-amplitude, full-mesh, non-Gaussian, and Möbius requirements. The full conformal-limit proposition remains open. These are exploratory written derivations, without an independent mathematical audit or a formal verification claim.

### Concurrent source synchronization

While publishing this batch, main advanced to
0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f. The lead read concurrent
session-1 [normalization-10.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-10.md)
in full at that commit. It independently proves the same
fixed-period punctured-graph mass conclusion by local current
comparison, followed by quasi-transitive sharpness on the
unweighted deleted graph. The present derivation instead invokes
the explicit periodic extension of ABF on the weak-bond model.
The overlap is credited; no priority or literature-novelty claim
is made. Neither proof was used as an input to the other's
initial derivation. Its later source-transfer hypotheses are
not imported here.

The team also read concurrent
[interface-boundary-04.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-04.md)
in full at that commit (blob 8cb52afe8d71227138fca776ca75335d66bf27f4).
Its QL4--QL17 and QL39--QL40 explicitly overlap the unique hidden
kernel, exponentially local complete scalar law, and further
finite decimation. It constructs the action by lexicographic
conditional odds, whereas this note invokes coupling interpolation
and local bond expectations. It also develops a local nonlinear
predictor and whole-axis compensated-pressure transfer under its
listed inputs. The finite-memory four-spin certificate here is a
separate quantitative construction. This is source coordination
after independent parallel derivations, without an independent
review of either route or an exclusivity claim.
