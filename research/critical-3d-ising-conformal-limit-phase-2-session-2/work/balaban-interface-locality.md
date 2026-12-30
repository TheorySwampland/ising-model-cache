# An exponentially local retained action from massive separator elimination

Date: 2026-10-28 (America/Los_Angeles). Exploration continuation from cache main `f3af2a10360d98855dff441eec50ba8e9c18fbc2`. The repository `AGENTS.md`, the complete unit `ENTRY.md`, and the exact problem were read. This is a forward author derivation, without an independent audit or a literature-priority claim.

## 1. Outcome

The conditional covariance estimate for a massive eliminated graph can be upgraded to a bound on the **complete retained interaction**, including every generated many-spin term. The proof uses an integral of actual local bond expectations. It does not expand the retained action into pair interactions or assume a small coupling for that action.

Let a finite set of original lattice spins be eliminated, and suppose its induced pair graph has a uniform arbitrary-field covariance row tail `chi rho^r`, with `rho<1`. The retained action admits an exact potential representation whose interaction norm, weighted exponentially in the diameter of its support, is uniformly bounded. Truncating its construction at graph radius `r` changes the unnormalized log density by at most

\[
 C\,|A|\rho^r,
\tag{BIL1}
\]

where `A` is the eliminated set. The bound is uniform over all retained spin records, all real magnetic backgrounds, the finite volume, and all allowed weakened bonds.

For the actual two-layer reflection film, this upgrades session 1's local conditional predictor result to a local representation of its **actual exterior marginal**. For the dyadic cut pressure, radius `r(h)=O(log(1/h))` pays an error `C h^2/L`. On a fixed multiple of the pressure scale, the entire exterior marginal has a total-variation approximation of order `h^(10/9)` by the resulting finite-range positive density.

There is also an exact repeated-integration statement. If every eliminated set stays inside one fixed original separator network whose induced pair graph has the above mass bound, the complete retained density can be recanonicalized after each integration with the **same** potential-norm constant. The bound does not accumulate a factor equal to the number of stages. [Balaban separator mass](balaban-separator-mass.md) supplies such a network in this continuation. The fixed-network restriction is essential: arbitrary subsequent deletions can destroy its massive hidden graph.

This is a local-interaction closure statement at a specified scope. The norm is bounded, not proved small. It is not an exponential-in-volume polymer norm, an absolute sum of Walsh coefficients, a critical fixed-point contraction, pressure noncollapse, or the full conformal-limit theorem.

## 2. The finite graph and the sole mass premise

Let `D` be a finite subset of `Z^3`, with free exterior boundary, and split it into eliminated vertices `A` and retained vertices `U`. Every pair bond satisfies

\[
 0\le J_{xy}\le\beta_c,
\]

and the degree is at most `Delta<=6`. Site fields `h_x` are arbitrary finite real numbers. Write the full exponential weight as

\[
 \exp\left\{H_U(\eta)+\sum_{i\in A}b_i(\eta)\sigma_i
             +\sum_{e\in E_A}J_e\sigma_{e_-}\sigma_{e_+}\right\},
\qquad
 b_i(\eta)=h_i+\sum_{z\in U:\,z\sim i}J_{iz}\eta_z.
\tag{BIL2}
\]

Here `H_U` contains the actual retained-retained bonds and retained site fields; `E_A` contains the bonds with both endpoints in `A`. Let `Z_A(b,J)` be the finite conditional partition function. The **exact** retained law is

\[
 \nu(\eta)\ \propto\ \exp\{H_U(\eta)+V_A(\eta)\},
 \qquad V_A(\eta)=\log Z_A(b(\eta),J).
\tag{BIL3}
\]

No retained marginal is replaced in this identity.

Use distances in a fixed potential nearest-neighbor graph on `A`, including possible zero-strength edges. Our mass premise is the following uniform assertion, also valid on every induced subgraph of `A` and after reducing any of its bonds:

\[
 0\le C_b(i,j)\le G_0(i,j),\qquad
 \sum_{j:d(i,j)\ge r}G_0(i,j)\le\chi\rho^r\quad(r\ge1),
 \qquad \sum_jG_0(i,j)\le\chi.
\tag{BIL4}
\]

The first inequality is the arbitrary-real-field Ding--Song--Sun comparison, in its entrywise form. It is not a Loewner comparison. The second and third inequalities are paid graph-specific zero-field estimates.

For an actual two-layer cut film, [session 1, interface-boundary-02.md at the starting main](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md), (FL9)--(FL15), supplies

\[
 \Delta=5,\qquad \chi=1500,\qquad \rho=1199/1200.
\tag{BIL5}
\]

That note was read in full. Its integer Watson-integral certificate and its already paid critical-coupling gap are adopted, not rerun as an independent audit. The public source for the arbitrary-field comparison is Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243), Corollary 1.3, equation (1.4), with the scope recorded in the cited note.

The present construction below only needs (BIL4). Consequently the stronger intersecting-network estimate in [balaban-separator-mass.md](balaban-separator-mass.md) is a second application, with that note's constants, rather than an assumption that a two-layer film estimate already covered an intersecting network.

## 3. A uniformly local bond expectation

For a bond `e={x,y}` in `E_A`, let

\[
 A_e(r)=\{i\in A:d(i,\{x,y\})\le r\},\qquad r\ge1.
\]

Keep the actual fields `b_i(eta)` on this set and its induced pair bonds, and impose a free boundary **in the eliminated graph**. Let

\[
 q_e^{(r)}(\eta;t)
 =\left\langle\sigma_x\sigma_y\right\rangle_{A_e(r),,tJ,,b(\eta)},
 \qquad 0\le t\le1,
\tag{BIL6}
\]

and let `q_e(eta;t)` denote the expectation on all of `A`. The local function depends only on retained spins adjacent to `A_e(r)`.

The association argument (FL17)--(FL19) of the cited film note applies on any ferromagnetic pair graph, including mixed fields. For the bond observable it gives

\[
 \left|\operatorname{Cov}_b(\sigma_x\sigma_y,\sigma_i)\right|
 \le C_b(x,i)+C_b(y,i).
\tag{BIL7}
\]

For completeness, if `delta_i(f)` is one half of the coordinate oscillation of `f`, then both `sum_i delta_i(f) sigma_i + f` and `sum_i delta_i(f) sigma_i - f` are increasing. Apply FKG to the matching-sign and opposite-sign pairs of these two functions for `f` and `g`; adding each pair cancels the cross terms and gives `|Cov(f,g)| <= sum_ij delta_i(f) delta_j(g) C(i,j)`. With `f=sigma_x sigma_y` and `g=sigma_i`, this is (BIL7).

Condition the complete eliminated measure further on the spins outside `A_e(r)`. Relative to the free local law in (BIL6), only its boundary fields change, by at most `Delta beta_c` at each boundary vertex. Every changed vertex is at distance at least `r` from each relevant endpoint. Interpolate these fields and apply (BIL7) and (BIL4) on the induced local graph. Averaging the extra conditioning proves

\[
 \boxed{
 |q_e(\eta;t)-q_e^{(r)}(\eta;t)|
 \le K\rho^r,
 \qquad K=2\Delta\beta_c\chi.
 }
\tag{BIL8}
\]

The constant is uniform in `eta,t,h,D,A`. When the ball already fills the endpoint component, the error is zero. Decreasing internal couplings to `tJ` and imposing boundary fields of either sign are covered by the stated scope of (BIL4).

## 4. An exact potential for every generated interaction

Scale **all** eliminated-eliminated bonds by `t`, while keeping the retained record and all fields fixed. Finite differentiation gives the identity

\[
 \boxed{
 V_A(\eta)
 =\sum_{i\in A}\log(2\cosh b_i(\eta))
    +\sum_{e\in E_A}J_e\int_0^1 q_e(\eta;t)\,dt.
 }
\tag{BIL9}
\]

The first term is exactly the `t=0` product partition function. Thus (BIL9) is neither a high-temperature series of the retained law nor a pair truncation of its action.

Separate the field-only constant

\[
 c_A(h)=\sum_{i\in A}\log(2\cosh h_i)
\]

and define the first local potential

\[
 U_i(\eta)=\log(2\cosh b_i(\eta))
                         -\log(2\cosh h_i).
\tag{BIL10}
\]

Since the derivative of `log cosh` has absolute value at most one,

\[
 \|U_i\|_\infty\le\sum_{z\in U:z\sim i}J_{iz}
                    \le\Delta\beta_c.
\tag{BIL11}
\]

Its support is the retained neighbor set of `i`, of diameter at most two. It vanishes when that set is empty. All these bounds are uniform even for unbounded real background fields.

For each eliminated bond define

\[
 \begin{split}
 \Psi_{e,1}(\eta)
   &=J_e\int_0^1q_e^{(1)}(\eta;t)\,dt,\\
 \Psi_{e,r}(\eta)
   &=J_e\int_0^1
       \big[q_e^{(r)}(\eta;t)-q_e^{(r-1)}(\eta;t)\big]dt,
       \qquad r\ge2.
 \end{split}
\tag{BIL12}
\]

The permitted support is

\[
 T_e(r)=\{z\in U:z\sim i\text{ for some }i\in A_e(r)\}.
\tag{BIL13}
\]

A function with empty support is a constant and may be included in `c_A`. The functions need not depend on every spin in their permitted support. Repeated supports are kept as separately labelled potentials; their sum gives an ordinary interaction indexed by subsets if desired.

Equations (BIL8) and (BIL12) give

\[
 \|\Psi_{e,1}\|_\infty\le\beta_c,
 \qquad
 \|\Psi_{e,r}\|_\infty
 \le2\beta_cK\rho^{r-1}\quad(r\ge2).
\tag{BIL14}
\]

At finite volume, the radius telescope eventually becomes constant. At any volume it is also absolutely summable by (BIL14). Hence (BIL9) becomes the exact interaction representation

\[
 \boxed{
 V_A(\eta)=c_A(h)+\sum_{i\in A}U_i(\eta)
                +\sum_{e\in E_A}\sum_{r\ge1}\Psi_{e,r}(\eta).
 }
\tag{BIL15}
\]

This equality includes the whole retained interaction. It is not restricted to quadratic response. The potentials are explicit finite Ising expectations and one-dimensional real integrals. At zero field every potential is invariant under simultaneous reversal of all retained spins, because the bond observable is even and the local law transforms by simultaneous spin reversal. No positivity is assigned to individual higher-order coefficients.

### 4.1 A uniform exponential-diameter norm

Use lattice `l1` distance for the diameter of a retained support. The geometry in (BIL13) gives

\[
 \operatorname{diam}T_e(r)\le2r+3.
\tag{BIL16}
\]

For a fixed retained site `z`, the number of eliminated edge anchors with `z in T_e(r)` is at most `C_0(r+2)^3`: an endpoint must lie in the lattice ball of radius `r+1` about `z`, there are at most `C(r+2)^3` such vertices, and each has at most six incident bonds. This bound uses only the ambient lattice geometry and remains valid for an intersecting separator. For a single two-layer film, the exponent can be improved to two, but that refinement is unnecessary here.

Define the interaction norm with labelled supports by

\[
 \|\mathcal V\|_a
 =\sup_{z\in U}
 \left[
 \sum_{i:z\in\operatorname{supp}U_i}
 e^{a\operatorname{diam}(\operatorname{supp}U_i)}\|U_i\|_\infty
 +\sum_{e,r:z\in T_e(r)}e^{a\operatorname{diam}T_e(r)}
                               \|\Psi_{e,r}\|_\infty
 \right].
\tag{BIL17}
\]

Choose, for example,

\[
 a=-\tfrac14\log\rho>0.
\tag{BIL18}
\]

Then `e^(2a)rho=sqrt(rho)<1`. Equations (BIL11), (BIL14), and (BIL16), together with the anchor count, give

\[
 \boxed{
 \|\mathcal V\|_a
 \le C(\Delta,\beta_c,\chi,\rho)<\infty.
 }
\tag{BIL19}
\]

For example the radius tail is bounded by a constant times
`beta_c K sum_(r>=2) (r+2)^3 exp(a(2r+3)) rho^(r-1)`, a convergent geometric-polynomial series. The singleton contribution is bounded by `Delta^2 beta_c exp(2a)`. Neither bound contains the volume, the field, the record, or the number of prior integrations.

The norm weights **diameter**. A support can contain order `r^3` spins, or order `r^2` for a film. Formula (BIL14) therefore does not give decay exponentially in support cardinality. Expanding these functions into Walsh monomials can incur a large combinatorial coefficient norm. Neither an exponential-in-volume polymer expansion nor a small Dobrushin constant follows from (BIL19).

## 5. A complete finite-range density with a quantitative error

For `r>=1`, truncate (BIL15) at that radius. Equivalently set

\[
 V_A^{(r)}(\eta)
 =\sum_{i\in A}\log(2\cosh b_i(\eta))
       +\sum_{e\in E_A}J_e\int_0^1q_e^{(r)}(\eta;t)dt.
\tag{BIL20}
\]

The resulting retained density is positive and has interactions of diameter at most `2r+3`, in addition to the original nearest-neighbor terms in `H_U`. It uses the same retained spin set, original couplings, and fields. It does not assume the original retained marginal is a product measure.

The sharper bondwise form of (BIL8), rather than the sum of shell estimates, gives

\[
 \boxed{
 \|V_A-V_A^{(r)}\|_\infty
 \le\beta_c K |E_A|\rho^r
 \le\Delta^2\beta_c^2\chi\,|A|\rho^r
 =:\varepsilon_{A,r}.
 }
\tag{BIL21}
\]

The second inequality uses `|E_A|<=Delta |A|/2`. In particular this is a deterministic error on the complete action, not an averaged residual under an unspecified exterior law.

Let `Z` and `Z^(r)` be the full finite partition functions after summing the exact and truncated retained densities. Positivity implies

\[
 |\log Z-\log Z^{(r)}|\le\varepsilon_{A,r},\qquad
 e^{-2\varepsilon_{A,r}}
 \le\frac{d\nu}{d\nu^{(r)}}
 \le e^{2\varepsilon_{A,r}}.
\tag{BIL22}
\]

Consequently each directed relative entropy is at most `2 epsilon_(A,r)` and

\[
 \|\nu-\nu^{(r)}\|_{\rm TV}
 \le\min\{1,e^{2\varepsilon_{A,r}}-1\}.
\tag{BIL23}
\]

These bounds do not require a covariance estimate on the retained measure. Attaching the **same exact conditional law of the eliminated spins given the retained spins** to both measures preserves this total-variation bound for the reconstructed full-spin laws.

The exact retained law inherits association from the original ferromagnetic law. The finite-range approximant is a positive density; this construction alone does not prove it retains FKG, Lee--Yang, reflection positivity, or the signed comparison used in the separate surface-mode note. No such property is used in (BIL21)--(BIL23).

## 6. Repeated integration inside a fixed massive network

Suppose `S` is a fixed set of original lattice vertices and that every induced subgraph of `S` satisfies (BIL4) with the same constants. Consider any finite nested sequence

\[
 A_0\subseteq A_1\subseteq\cdots\subseteq A_N\subseteq S\cap D.
\tag{BIL24}
\]

At stage `j`, retain `U_j=D\setminus A_j`. Its exact density is the original retained pair Hamiltonian plus `log Z_(A_j)` as in (BIL3). Integrating `A_(j+1)\setminus A_j` from this density gives

\[
 \sum_{\sigma_{A_{j+1}\setminus A_j}}
 \sum_{\sigma_{A_j}} e^{H_D(\sigma)}
 =\sum_{\sigma_{A_{j+1}}}e^{H_D(\sigma)}.
\tag{BIL25}
\]

The resulting complete effective density is therefore again of form (BIL3), with hidden pair graph `A_(j+1)`. Its conditional fields from the still retained spins are arbitrary real fields of exactly the allowed type. Applying the same construction directly to this union recanonicalizes the action with the bound (BIL19), independent of `j` or `N`.

This proves a genuine, narrowly specified induction statement:

\[
 \boxed{
 \text{Exact elimination inside one massive original network}
 \quad\Longrightarrow\quad
 \sup_{0\le j\le N}\|\mathcal V_{A_j}\|_a\le C.
 }
\tag{BIL26}
\]

One must retain the latent original pair-graph representation. Applying Ding--Song--Sun directly to the visible many-spin action is unnecessary and would be unjustified. Recanonicalization also avoids summing the norms of all individual elimination increments, which would introduce a spurious stage-count loss.

The separator network supplied in [balaban-separator-mass.md](balaban-separator-mass.md) is an actual application of this statement. For a fixed network, deleting any of its subsets leaves the same mass constants available. The exact new marginal may remain critical because the uneliminated spins are still correlated through the generated interactions. Locality of that interaction is fully consistent with criticality.

The assertion does not permit a new, unrelated deleted network at each coarse scale unless the accumulated hidden union still satisfies a uniform version of (BIL4). The union can approach the full critical three-dimensional graph, where a uniform susceptibility bound is false. A critical-compatible extension beyond the fixed massive hidden set is a remaining renormalization problem.

### 6.1 A finite-range block core with an exponentially small distant remainder

There is a useful stronger form when the eliminated set is the complete periodic separator from the parallel mass note,

\[
 \Sigma_m=\{x\in\mathbb Z^3:x_i\equiv0\pmod m
                       \text{ for at least one }i\},
 \qquad m\ge3.
\tag{BIL27}
\]

Use a finite box consisting of whole cells, with its inherited free boundary, and eliminate `A=D intersect Sigma_m`. The retained components are

\[
 I_z=mz+\{1,\ldots,m-1\}^3.
\tag{BIL28}
\]

Group the entire spin configuration on each `I_z` into one block variable. Its state space is finite; no block magnetization is substituted for that configuration. All original retained-retained bonds stay within individual blocks. The action (BIL15) therefore gives an exact finite-state block density.

For `m>=12`, let `R_m=floor(m/4)-2>=1`. Keep all singleton terms and all terms `Psi_(e,r)` with `r<=R_m` in a core interaction. Every such support has lattice diameter at most `2R_m+3<m`. In each coordinate it can consequently meet at most two adjacent interiors `I_z`: meeting interiors whose indices differ by two would require a coordinate distance at least `m+2`. Hence every core term involves at most eight blocks, and their coarse `l-infinity` diameter is at most one. This is an arbitrary-strength finite-range core, with all its many-spin dependence kept.

Let `mathcal R_m` be the sum of the remaining radius terms, and define its coarse interaction norm by

\[
 \|\mathcal R_m\|_{a,\mathrm{block}}
 =\sup_z\sum_{\substack{e,r>R_m:\ T_e(r)\cap I_z\ne\varnothing}}
 e^{a\operatorname{diam}_\infty\mathcal B_e(r)}
          \|\Psi_{e,r}\|_\infty,
 \quad
 \mathcal B_e(r)=\{w:T_e(r)\cap I_w\ne\varnothing\}.
\tag{BIL29}
\]

Take the same fixed `a=-log(rho)/4` as in (BIL18), using the network mass constants, which are uniform in `m`. A support obeys

\[
 \operatorname{diam}_\infty\mathcal B_e(r)
 \le1+(2r+3)/m.
\tag{BIL30}
\]

For a fixed block `I_z`, the number of anchors whose radius-`r` support meets it is at most `C(m+r)^3`, by the same bounded-degree lattice count. Equations (BIL14) and (BIL30) give

\[
 \begin{split}
 \|\mathcal R_m\|_{a,\mathrm{block}}
 &\le C\sum_{r>R_m}(m+r)^3
                  e^{2ar/m}\rho^{r-1}\\
 &\le C\sum_{r>R_m}(m+r)^3\rho^{r/2}
 \le C' m^3\exp[-c m],\qquad c=-\tfrac18\log\rho>0.
 \end{split}
\tag{BIL31}
\]

The harmless fixed factors in (BIL30), and the floor error in `R_m`, are absorbed in `C'`. The last bound follows by writing `r=R_m+n`, summing the geometric-polynomial moments of `rho^(n/2)`, and using `R_m>=m/4-3`. In particular the constants do not worsen as the block spacing increases.

This gives the actual complete block-density decomposition

\[
 \boxed{
 H_{\mathrm{eff},m}
 =\sum_z H_{I_z}+\mathcal V_m^{\mathrm{core}}+\mathcal R_m
          +\text{record-independent scalar},
 \qquad
 \operatorname{range}_{\mathrm{block}}\mathcal V_m^{\mathrm{core}}\le1,
 \quad
 \|\mathcal R_m\|_{a,\mathrm{block}}\le C m^3e^{-cm}.
 }
\tag{BIL32}
\]

The core interaction norm is bounded by `C m^3`, for example by summing the uniform microscopic norm over all sites of one retained block. It is not a small interaction. The generated local many-spin terms cannot be discarded. The finite-range core alone is a positive density, but no FKG or Lee--Yang preservation for that truncation is inferred. The small quantity in (BIL32) is precisely the **distant remainder in the stated coarse diameter norm**, not the whole critical effective interaction or a polymer norm weighted by support volume.

This block consequence was proposed by the research lead and is proved here with the full support and norm count. It supplies an actual local-core-plus-small-remainder structure for the original model. Applying another coarse transformation to the strong core, or obtaining a contraction transverse to a critical surface, remains a separate theorem.

## 7. The actual interface pressure and exterior law

Specialize back to one finite reflection cut from [interface-allocation.md](interface-allocation.md). Its component is `Q_(ell,j)`, its active bridge face has area `A_F`, its eliminated set consists of the two endpoint layers, and

\[
 |A|=2A_F,\qquad |Q_{\ell,j}|=2\ell A_F.
\tag{BIL33}
\]

Keep every bridge coupling `s beta_c`, `0<=s<=1`, and every uniform field `t`. The film constants (BIL5) apply throughout. Define

\[
 C_{\rm film}=50\beta_c^2\chi.
\]

Equation (BIL21) becomes

\[
 |\log Z_{\ell,j,s,t}-\log Z^{(r)}_{\ell,j,s,t}|
 \le C_{\rm film}A_F\rho^r.
\tag{BIL34}
\]

At zero coupling the two halves are independent in the exact graph. The approximant is defined by precisely the same local-film prescription at that endpoint. Define `F_s(h)=log Z_(s,h)-log Z_(s,0)`, and define `F_s^(r)` with the truncated action. The magnetic cut increment is `F_1(h)-F_0(h)`. Four applications of (BIL34) give

\[
 \left|[F_1(h)-F_0(h)]-[F_1^{(r)}(h)-F_0^{(r)}(h)]\right|
 \le4C_{\rm film}A_F\rho^r.
\tag{BIL35}
\]

Use the actual positive dyadic pressure telescope of (IA17)--(IA19), with scales `ell=2^kL`, three stages per scale, and the same finite free graphs at every step. Let `D_L^(r)(h)` be the series obtained by inserting the approximated cut increment. The exact positive series converges and the replacement errors are absolutely summable, so this new series is well defined. From (BIL33),

\[
 \boxed{
 \left|P(h)-p_L^{\rm f}(h)-D_L^{(r)}(h)\right|
 \le12C_{\rm film}\frac{\rho^r}{L}.
 }
\tag{BIL36}
\]

Indeed each stage error divided by its volume is at most `2 C_film rho^r/ell`; the three stages and `sum_(k>=0)(2^kL)^(-1)=2/L` give the displayed constant. The approximated cut increments need not individually be positive; only their controlled series is used.

For `0<h<1`, choose

\[
 r(h)=\max\left\{1,
 \left\lceil\frac{2\log(1/h)}{-\log\rho}\right\rceil\right\}.
\tag{BIL37}
\]

Then `rho^(r(h))<=h^2`. At `L=ceil(q P(h)^(-1/3))`, the already adopted actual magnetic bound `P(h)>=c h^(4/3)` gives

\[
 \boxed{
 \frac{|P(h)-p_L^{\rm f}(h)-D_L^{(r(h))}(h)|}{P(h)}
 \le C_q h^2P(h)^{-2/3}
 \le C_q' h^{10/9}\longrightarrow0.
 }
\tag{BIL38}
\]

The finite-range effective action has diameter at most `2r(h)+3`. Since `P(h)<=h`, the pressure length is at least `h^(-1/3)`, and this range divided by the pressure length tends to zero. Constants are deliberately inefficient but fixed.

There is a stronger finite-component conclusion. If `ell<=q P(h)^(-1/3)` with fixed `q`, the whole action error in (BIL34) is at most

\[
 C_q h^2P(h)^{-2/3}=O_q(h^{10/9}).
\tag{BIL39}
\]

Equations (BIL22)--(BIL23) therefore prove, uniformly over `s in [0,1]`, all three rectangle stages, and every real uniform field `t`,

\[
 \boxed{
 \|\nu_{\ell,j,s,t}-\nu^{(r(h))}_{\ell,j,s,t}\|_{\rm TV}
 =O_q(h^{10/9}).
 }
\tag{BIL40}
\]

Here `h` sets the box size and truncation radius; the uniform real background `t` need not equal `h`. The directed entropies obey the same order. The estimate is for the entire retained exterior marginal of that finite component. It is not uniform over arbitrarily large dyadic components in total variation; (BIL36) separately handles the full dyadic tail at the pressure level.

Session 1's (FL28)--(FL38) replaced the film source by local conditional predictors while preserving each actual exterior marginal. The present construction gives an explicit local interaction for that marginal itself. It therefore pays a previously separate representation issue. It does not pay the critical correlations of the new finite-range density or its even-source response.

## 8. Scope of the remaining induction problem

The outcome implements a part of the Bałaban organizing principle: specify a complete class of effective densities, prove a quantitative norm, and identify exactly which further integration preserves it. Bałaban's [1988 primary abstract](https://link.springer.com/article/10.1007/BF01217741) describes such preservation of complete effective densities, including large-field domains, for its own lattice gauge setting. No theorem about the Ising fixed point is imported from that paper.

The useful new facts here are (BIL15), (BIL19), (BIL21), and the fixed-network induction (BIL26). For the original interface problem, (BIL36)--(BIL40) pay the complete finite-range action replacement with an error that vanishes at the pressure scale. These statements keep all induced interactions and all retained records.

The unresolved issue has become more concrete. The actual retained law is now a uniformly exponentially local interacting law, with a specified finite-range approximation in fixed pressure-sized boxes. Its norm need not be small, and its long-distance correlations carry the critical bulk response. The constant bound does not give a contraction of the effective interaction, a bound on the collective high surface modes, or the weighted bulk-current survival estimate isolated in [interface-depth.md](interface-depth.md). A further scale transformation must either preserve a suitably enlarged latent representation or control the generated many-spin interaction directly. The present fixed-network result does not silently assume either step.

No original-target conclusion about a fixed nonzero power normalization, uniqueness of the limit, non-Gaussianity, or special conformal covariance follows merely from this local action representation. The complete problem remains open.

## 9. Provenance

The specific film constants and local response estimate come from session 1's [interface-boundary-02.md at f3af2a1](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md), read-only and read in full. That source explicitly records the FSS critical-coupling input, its rational certificate, Ding--Song--Sun's arbitrary-field comparison, and the old magnetic lower bound. The current note adopts those already stated results at their exact scopes. The DSS primary abstract and the Bałaban primary publisher record were also consulted during this continuation.

The general localization proof, coupling-interpolation potential, uniform exponential-diameter norm, complete action truncation, and fixed-massive-network composition are derived above. The intersecting separator network itself is the parallel lead derivation in [balaban-separator-mass.md](balaban-separator-mass.md). No file in session 1 or the frozen Phase 1 source is modified. These are exploratory written proofs; no independent mathematical review or formal verification is asserted.
