# A strong-core decimation lemma with a stable many-spin remainder

Date: 2026-10-28 (America/Los_Angeles). Research note for Phase 2, session 5. Input snapshot: `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The root `AGENTS.md` and the complete session-5 `ENTRY.md` were read. Only the indicated session-2 source files were read; no other unit was modified. This is an author derivation, not an independent audit or a novelty claim.

Continuation, 2026-10-29: [local-core-absorption.md](local-core-absorption.md) removes the finite-depth restriction of the decomposition used below by absorbing every generated range-one coarse term into the strong core. It proves a contracting distant remainder at every finite iteration, with growing alphabets. [surface-fiber-renormalization.md](surface-fiber-renormalization.md) additionally develops an exact collar-and-magnetization compression. The original statements below are retained as the derivation on which these continuations build; their finite-depth limitation is no longer the strongest available conclusion.

## 1. Outcome

There is an alphabet-independent and strong-core-independent stability theorem for a restricted, actual coarse transformation. It applies to a complete many-spin interaction

\[
H=H_0+W,\qquad \operatorname{range}_\infty H_0\le R,
\qquad \|W\|_a\le\varepsilon.
\tag{ST1}
\]

No smallness or pair-spin form is imposed on `H_0`. Choose hidden sites whose pairwise infinity distance is greater than `R`. Their conditional law under the core alone is a product, even though each factor can be arbitrarily strong and depend on nearby retained records. Smallness is required only of the complete many-spin remainder `W`.

After exact integration of these hidden variables, the new core has range at most `2R`, and the complete remaining correction has an exponential-diameter interaction representation satisfying

\[
\|W'\|_{a/8}\le C(a,R)\varepsilon.
\tag{ST2}
\]

The constants are independent of the finite alphabet, the magnitude of `H_0`, the retained record, the volume, and local source fields included in `H_0`. There is also a local Lipschitz version for two small remainders. Thus the result controls a neighborhood of the actual action, not only an exact latent ferromagnetic orbit.

Grouping into `b`-cubes with fixed integer `b>=8` restores the same exponent `a` and core range one. If one old variable per `b^3`-cube is eliminated, the alphabet changes explicitly by `q -> q^(b^3-1)`. The remainder can grow by a fixed factor `K(a,b)` per step. Starting with the actual separator remainder `C m^3 exp(-c m)`, this gives a number of exact, rescaled steps proportional to `m` while the distant remainder remains exponentially small in `m`. The alphabet and the strong core grow; there is no contraction or fixed-point assertion.

### The four scope questions

1. **Object being compared:** the complete zero-source action and its real perturbations, not merely a source experiment.
2. **Hidden geometry:** the second step integrates whole old cell variables outside the original separator network. The old fixed-network recanonicalization is not used.
3. **Boundary law:** all integrations are exact and use the same retained record. No exterior law is replaced.
4. **Block-length dependence:** after the initial input, the stability constants depend only on the chosen diameter exponent and the fixed blocking factor. The starting small remainder depends on `m`; the strong core and alphabet are displayed rather than hidden in constants.

## 2. Interaction class and exact core integration

Work first in a finite set `V subset Z^3`, with arbitrary finite site spaces `S_i` and positive product reference weights. Use infinity distance `d` and diameter. All statements extend to labelled interactions, so several terms may have the same permitted support. Constants with empty support are discarded from interaction norms.

Write

\[
H_0(s)=\sum_X\Phi_X(s_X),\qquad
\Phi_X=0\quad\text{if }\operatorname{diam}_\infty X>R,
\]

and, for the perturbation,

\[
\|W\|_a:=\sup_{i\in V}\sum_{X\ni i}
 e^{a\operatorname{diam}_\infty X}\|W_X\|_\infty.
\tag{ST3}
\]

Let `A subset V` satisfy

\[
i\ne j\in A\quad\Longrightarrow\quad d(i,j)>R,
\qquad U=V\setminus A.
\tag{ST4}
\]

Every core term contains at most one hidden site. Consequently, for a retained record `eta`,

\[
H_0(\sigma_A,\eta)
=H_U^0(\eta)+\sum_{i\in A}h_i(\sigma_i;\eta),
\quad h_i\text{ depends on }\eta\text{ only in }B_R(i)\cap U.
\tag{ST5}
\]

Define `Z_i(eta)` and `p_i^eta` by normalizing the one-site weight `exp(h_i)` against its reference weight. The exact unperturbed output is

\[
H_0'(\eta)=H_U^0(\eta)+\sum_{i\in A}\log Z_i(\eta),
\qquad \operatorname{range}_\infty H_0'\le2R.
\tag{ST6}
\]

An additive constant in every `log Z_i` can be removed by evaluating at one fixed reference record. This avoids any `log |S_i|` cost. If `||Phi||_0` is finite, the resulting explicit representation obeys

\[
\|\Phi'\|_0
\le[1+2(2R+1)^3]\|\Phi\|_0.
\tag{ST7}
\]

Indeed, the oscillation of `log Z_i` relative to that reference is at most `2 sum_(X containing i)||Phi_X||`, and a retained site is within distance `R` of at most `(2R+1)^3` hidden anchors. Equation (ST7) is deliberately coarse. It is not needed for the smallness argument.

The remaining exact action is the relative log partition function

\[
F(W;\eta)=\log E_{\otimes_{i\in A}p_i^\eta}
                 \exp\!\left(\sum_X W_X(\sigma_A,\eta)\right).
\tag{ST8}
\]

The task is to represent `F` locally without assuming that the retained law mixes.

## 3. Uniform mixing of only the hidden perturbation

Put

\[
K_s=\sup_{n\ge0}(n+1)^3e^{-sn}<\infty,
\quad b_0=a/2,
\quad \theta=2K_{a/2}\varepsilon.
\tag{ST9}
\]

Assume `theta<=1/2`. Under a fixed retained record and an arbitrary product reference in (ST8), a valid interdependence matrix for hidden single-site conditionals is

\[
C_{ij}=2\sum_{X\ni i,j}\|W_X\|_\infty\quad (i\ne j),
\qquad C_{ii}=0.
\tag{ST10}
\]

For clarity, this bound follows directly from interpolation of a finite probability vector. If a log density is changed by `g`, its total-variation change is at most `osc(g)/2`. Changing the value at hidden site `j` changes the log density at `i` by a function of oscillation at most `4 sum_(X containing i,j)||W_X||`. This proves (ST10), with an intentionally nonoptimal constant.

Since a support of infinity diameter `n` contains at most `(n+1)^3` sites,

\[
\sup_i\sum_j e^{b_0d(i,j)}C_{ij}
\le2\sup_i\sum_{X\ni i}|X|e^{b_0\operatorname{diam}X}\|W_X\|
\le\theta\le\tfrac12.
\tag{ST11}
\]

The nonnegative resolvent `D=(I-C)^(-1)` therefore satisfies

\[
\sup_i\sum_j e^{b_0d(i,j)}D_{ij}\le(1-\theta)^{-1}.
\tag{ST12}
\]

These statements remain valid after deleting any perturbation terms, conditioning on any hidden boundary, or interpolating between two perturbations of norm at most `epsilon`. They never require a Dobrushin bound for the full retained critical law.

Here is the finite comparison fact used below, with its short proof. If two hidden Gibbs systems on the same sites have single-site discrepancy at site `j` bounded by `b_j`, and one has interdependence matrix `C`, couple random-scan single-site heat baths using optimal one-site couplings. In a stationary coupling their mismatch probabilities satisfy `p_i <= b_i + sum_j C_ij p_j`. Hence `p <= D b`, and, for any observable `f`,

\[
|E f-E'f|\le\sum_i\operatorname{osc}_i(f)\sum_jD_{ij}b_j.
\tag{ST13}
\]

All spaces here are finite; a stationary coupling exists. The geometric series in (ST12) proves the comparison without a separate imported theorem.

## 4. Localizing an interaction expectation

For a finite support `X`, let

\[
N_r(X)=\{z\in V:d(z,X)\le r\},\qquad r=0,1,\ldots.
\]

For an interaction `W_t` with `||W_t||_a<=epsilon`, form a local hidden measure on `A intersect N_r(X)` using the same one-site factors `p_i^eta` and only perturbation terms with complete permitted support contained in `N_r(X)`. Denote its expectation of an observable `f_X` by `q_X^(r)(eta;t)`. Its retained dependence is contained in

\[
T_X(r):=U\cap N_{r+R}(X),
\quad \operatorname{diam}T_X(r)\le\operatorname{diam}X+2(r+R).
\tag{ST14}
\]

Let `q_X(eta;t)` be the expectation under the full hidden measure. Condition that full measure on all hidden sites outside `N_r(X)`. Relative to the local measure, its single-site change at `j` is caused only by perturbation terms whose supports leave `N_r(X)`. By the same log-density interpolation,

\[
b_j\le\sum_{Y\ni j:\,Y\not\subset N_r(X)}\|W_{t,Y}\|
\le\varepsilon\exp[-a\,d(j,V\setminus N_r(X))].
\tag{ST15}
\]

The empty-complement case gives zero error. For `i in X`, the distance in the last expression is at least `r-d(i,j)` when that is positive. Thus

\[
b_j\le\varepsilon e^{-b_0r}e^{b_0d(i,j)}.
\]

Apply (ST13), (ST12), and `osc_i(f_X)<=2||f_X||`. Average over the exterior hidden conditioning. The resulting all-record estimate is

\[
\boxed{
|q_X(\eta;t)-q_X^{(r)}(\eta;t)|
\le\frac{2\varepsilon}{1-\theta}
|X|\,\|f_X\|_\infty e^{-b_0r}.
}
\tag{ST16}
\]

The presence of arbitrarily strong core terms does not enter: their hidden conditional product factors are identical on both sides of the comparison. Their retained dependence is fully included in the finite enlargement by `R` in (ST14).

## 5. Complete output and a Lipschitz estimate

Take two perturbations `W^(0),W^(1)` of norm at most `epsilon`, use a common labelled support list, and set

\[
\Delta W=W^{(1)}-W^{(0)},\quad
\delta=\|\Delta W\|_a,\quad
W_t=W^{(0)}+t\Delta W.
\]

Finite differentiation gives the exact identity

\[
F(W^{(1)};\eta)-F(W^{(0)};\eta)
=\sum_X\int_0^1 E_{\eta,W_t}\Delta W_X\,dt.
\tag{ST17}
\]

For `f_X=Delta W_X`, apply Section 4 and define the labelled output potentials

\[
\begin{split}
\Psi_{X,0}&=\int_0^1q_X^{(0)}(\eta;t)\,dt,\\
\Psi_{X,r}&=\int_0^1[q_X^{(r)}(\eta;t)-q_X^{(r-1)}(\eta;t)]\,dt,
\qquad r\ge1.
\end{split}
\tag{ST18}
\]

Their permitted supports are `T_X(r)`. The finite-volume telescope is exact, and (ST16) gives

\[
\|\Psi_{X,0}\|\le\|\Delta W_X\|,
\qquad
\|\Psi_{X,r}\|
\le\frac{4\varepsilon}{1-\theta}|X|\|\Delta W_X\|
                      e^{-b_0(r-1)}.
\tag{ST19}
\]

Set `a'=a/8`. Define the finite constants

\[
\begin{split}
A_{a,R}&=e^{2a'R}(2R+1)^3,\\
B_{a,R}&=4e^{b_0+2a'R}K_{a-a'}
 \sum_{r\ge1}[2(r+R)+1]^3e^{-(b_0-2a')r}.
\end{split}
\tag{ST20}
\]

The series converges because `b_0-2a'=a/4>0`. For each fixed retained site `z`, membership in `T_X(r)` implies that `X` intersects `B_(r+R)(z)`. Sum first over one such point of `X`, then use

\[
\sum_{X\ni x}|X|e^{a'\operatorname{diam}X}\|\Delta W_X\|
\le K_{a-a'}\delta.
\]

Equations (ST14) and (ST19) then prove

\[
\boxed{
\|\Psi\|_{a/8}
\le\left(A_{a,R}
       +\frac{B_{a,R}\varepsilon}{1-2K_{a/2}\varepsilon}\right)\delta.
}
\tag{ST21}
\]

This is an existence bound for an explicit interaction representation of the exact action difference, modulo record-independent constants. It is not a claim that every representation of the same action has this norm. Taking `W^(0)=0` gives the complete correction `W'` in (ST2). All orders and all many-spin dependencies are included; there is no series truncation in powers of `W`.

### 5.1 Infinite-volume specification, not infinite-volume density

In infinite volume assume that the core and the perturbations are interactions on `Z^3`, with finite core range and the displayed uniform norms; periodic choices are allowed. Define each local quantity in (ST18) directly in the finite set `A intersect N_r(X)`. The visible record outside that set enters its one-site reference factors only through the explicitly included collar `N_(r+R)(X)`. Thus these are finite-cylinder functions even when the original perturbation has arbitrarily large supports.

The conditional hidden system has a unique Gibbs kernel for every retained record. One way to see this without assuming a pre-existing infinite kernel is to compare finite-volume measures with any two hidden boundary conditions by (ST13). For a fixed observed site at distance `s` from the varying boundary, the same weighted argument as (ST15)--(ST16) bounds the discrepancy by `C epsilon exp(-b_0 s)`. Perturbation terms of arbitrarily large diameter crossing that boundary are already paid by the first inequality in (ST15); they are not silently treated as finite range. The core introduces no hidden-to-hidden boundary bond by (ST4). This proves local convergence independent of hidden boundary, uniformly in the retained record.

For the effective action, only relative energies are defined. If two retained records differ on a finite set `Delta`, the sum of their output interaction differences is absolutely convergent, since

\[
\sum_{T:T\cap\Delta\ne\varnothing}
 |\Psi_T(\eta')-\Psi_T(\eta)|
\le2|\Delta|\|\Psi\|_0.
\]

To identify this sum, first restrict the input interaction and the hidden integration to growing finite volumes, retaining the finite core collar. The identity (ST17)--(ST18) is exact there. Every fixed term `(X,r)` eventually agrees with its infinite-lattice cylinder definition; the majorants in (ST19)--(ST21) are summable over all labels whose permitted support meets `Delta`, independently of the volume. Dominated convergence therefore identifies the limiting relative log partition ratio with the stated interaction difference. This is a limit of finite relative partition functions, not an infinite additive log partition function.

Finally, finite-volume summation and the DLR identity show that the marginal of any Gibbs state of `H_0+W` has this effective specification. Equivalently, changing a retained record on `Delta` is a bounded summable perturbation of the unique hidden kernel, whose relative normalizing factor is the same partition ratio just identified. No uniqueness of the initial or retained Gibbs state is asserted; the conditional uniqueness concerns only the sparsely selected hidden variables. The norm estimate (ST21) applies to their effective interactions and is not an infinite-volume total-variation bound between critical states.

## 6. A fixed rescaled map and its depth budget

Specialize to `R=1`, the same alphabet of size `q` at every site, and a fixed integer `b>=8`. First integrate the variables on `A=b Z^3`. Then group the remaining variables in each half-open cube

\[
B_z=bz+\{0,\ldots,b-1\}^3
\]

into a single new variable. Exactly one site in each cube has been integrated, so

\[
q_{\rm new}=q^{b^3-1}.
\tag{ST22}
\]

For an old permitted support `T`, write `bar T={z:T intersects B_z}`. The elementary geometric bounds are

\[
\operatorname{diam}\bar T\le1+\frac{\operatorname{diam}T}{b},
\qquad
\operatorname{diam}T\le2\ \Longrightarrow\ 
\operatorname{diam}\bar T\le1.
\tag{ST23}
\]

For the second assertion, two group indices differing by at least two would force old coordinate separation at least `b+1>2`. Thus the strong core returns to block range one. For the remainder, summing over the at most `b^3` old sites in a new block gives

\[
\|\overline W'\|_a
\le e^a b^3\|W'\|_{a/b}
\le e^a b^3\|W'\|_{a/8}.
\tag{ST24}
\]

The exponent is restored without appealing to a smaller future radius of locality.

Choose

\[
\varepsilon_*:=\min\{1,(4K_{a/2})^{-1}\},
\quad
K:=e^a b^3(A_{a,1}+2B_{a,1}\varepsilon_*)>1.
\tag{ST25}
\]

Whenever the current remainder has norm `epsilon<=epsilon_*`, the same exact rescaled map gives

\[
\varepsilon_{\rm new}\le K\varepsilon.
\tag{ST26}
\]

The map has fixed geometry and a fixed norm exponent; its constants do not depend on the alphabet or strong core. It can be iterated `n` times whenever `K^n epsilon_0<=epsilon_*`. The explicit alphabet after `j` steps is

\[
q_j=q_0^{(b^3-1)^j}.
\tag{ST27}
\]

One rough unweighted core bound, obtained from (ST7) and regrouping, is
`||Phi_j||_0 <= (55 b^3)^j ||Phi_0||_0`. Large core growth is allowed and not counted as small.

If

\[
\varepsilon_0\le C_0m^3e^{-cm},
\]

then, for sufficiently large `m`, every integer

\[
0\le j\le n_m:=\left\lfloor\frac{cm}{2\log K}\right\rfloor
\]

is admissible, and

\[
\boxed{
\varepsilon_j\le C_0m^3e^{-cm/2},\qquad
\operatorname{range}_{\rm block}H_{0,j}\le1.
}
\tag{ST28}
\]

The physical block side is proportional to `m b^j`. The retained fraction relative to the starting full-cell variables is `(1-b^(-3))^j`. These estimates are actual multistep action bounds, but the changing alphabet prevents their interpretation as a controlled scalar fixed-point orbit.

Optional variant: if `b` is even, eliminate the color class `2 Z^3` instead. It also meets (ST4), and each `b`-cube retains exactly `7b^3/8` old variables. All constants above remain valid, while (ST22), (ST27), and the retained fraction change accordingly. The one-site-per-cube version is sufficient for the theorem.

## 7. Application to the actual separator action

The read-only source [session-2/work/balaban-interface-locality.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md), BIL27--BIL32, gives the following author-derived input at `m>=12`:

\[
H_{\mathrm{eff},m}=H_{\mathrm{core},m}+W_m+\text{constant},
\quad \operatorname{range}_{\mathrm{block}}H_{\mathrm{core},m}\le1,
\quad \|W_m\|_a\le C_0m^3e^{-cm}.
\tag{ST29}
\]

Here the eliminated original set is the separator `Sigma_m`, and every retained variable is the complete configuration of the interior `I_z=mz+{1,...,m-1}^3`. Thus `q_0=2^((m-1)^3)`. The constants `a,c,C_0` are fixed, independent of `m`.

For all sufficiently large `m`, (ST21)--(ST28) apply. The first additional integration eliminates the entire interiors `I_z` with `z in b Z^3`. Its cumulative original hidden set is

\[
\Sigma_m\ \cup\!\bigcup_{z\in b\mathbb Z^3} I_z,
\tag{ST30}
\]

which strictly leaves the old separator network and actually integrates variables appearing in its strong core. Later steps integrate full groups of surviving cell configurations. They receive every generated many-spin term from the preceding step. No term is projected back to a pair Hamiltonian.

Moreover, replacing the starting remainder by `W_m+Q` with a sufficiently small arbitrary real many-spin interaction `Q` is covered by the same theorem and its Lipschitz estimate. Such a perturbation need not admit any latent ferromagnetic pair representation. This is the point at which the statement adds stability beyond the exact fixed-period scalar-locality orbit already proved in session 2.

Any single-site real source on the full-cell variables can be included in the strong core. The conditional estimates remain uniform in those source strengths. This is exact source-dependent integration; it is not an assertion of a common source-independent decoder or of a new moment-normalization estimate.

## 8. Relation to the latest scalar orbit and remaining target

The same snapshot's [balaban-hidden-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md), HF7--HF16, already proves exponentially local exact scalar laws for every finite accumulated period, with period-dependent hidden mass constants. Its companion [balaban-scalar-decimation.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md), SD19--SD25, records the exact scalar composition and a slow finite-volume locality diagonal. Those results are not claimed again here.

The present gain is a perturbatively stable complete-action class with explicit constants independent of the core and alphabet, an exact rescaled map, and a depth budget that increases with the initial separator scale. Its proof uses only a weak conditional hidden system; the retained law can remain critical.

The limitation is sharp in the formulation: `K>1`, and the entire collection of retained microscopic configurations survives inside an alphabet that grows very rapidly. No finite set of relevant coordinates has been isolated; no field amplitude is renormalized; no transverse contraction or original-model entry to a scalar fixed-point neighborhood has been proved. The next substantive step would be a controlled compression of the strong local block variables, or a sharper norm which gives an actual contraction after separating the critical coordinates. Neither follows from the small distant remainder alone.

All claims above are written derivations. The original non-Gaussian conformal-limit proposition remains unresolved. The complementary [scalar influence obstruction](scalar-influence-escape.md) explains why replacing these full-cell variables by one raw spin per growing cell does not preserve this local class.

## 9. Explicit linearization in the weak remainder

The same proof gives more than a Lipschitz estimate. With the core held fixed, define

\[
\mathcal L_{H_0,A}(W;\eta)
 :=\sum_X E_{\otimes_{i\in A\cap X}p_i^\eta}
                         W_X(\sigma_{A\cap X},\eta),
\qquad
\mathcal N(W):=F(W)-\mathcal L_{H_0,A}(W).
\tag{ST31}
\]

The displayed averaging uses only the hidden coordinates occurring in `X`; the other product factors integrate to one. It is an explicit linear map in `W`, with a kernel determined by the complete strong core. Each term has permitted visible support `T_X(0)=U intersect N_R(X)`. Therefore, with `a'=a/8` and `A_(a,R)` from (ST20),

\[
\boxed{\|\mathcal L_{H_0,A}(W)\|_{a/8}
       \le A_{a,R}\|W\|_a.}
\tag{ST32}
\]

This bound follows from the radius-zero support count in Section 5 and contains no core-strength or alphabet factor.

### 9.1 A quadratic complete interaction remainder

In the radius-zero local system on `A intersect X`, compare the law with perturbation `tW` to the product law. A hidden single-site log-density changes by a function of oscillation at most `2t sum_(Y containing i, Y subset X)||W_Y||`, so its total-variation discrepancy from the product conditional is at most `t epsilon`. Use (ST13) with the **product system** as the comparison system; its interdependence matrix is zero. Consequently, for any `f_X`,

\[
|E^{(0)}_{\eta,tW}f_X-E_{\otimes p_i^\eta}f_X|
\le2t\varepsilon |X|\|f_X\|_\infty.
\tag{ST33}
\]

No denominator is needed in this particular comparison. It is a finite-product comparison of a local observable; it is not a mixing assertion for the visible law.

In the construction (ST18) for `F(W)=F(W)-F(0)`, replace only the radius-zero potential by

\[
\widehat\Psi_{X,0}
 =\int_0^1q_X^{(0)}(\eta;t)\,dt
   -E_{\otimes p_i^\eta}W_X,
\]

and leave the radius-`r>=1` telescope unchanged. This is an exact interaction representation of `mathcal N(W)`. Equation (ST33), integrated with `f_X=W_X`, gives

\[
\|\widehat\Psi_{X,0}\|
\le\varepsilon|X|\|W_X\|.
\]

For the radius shells, apply (ST16) to `tW`; its smallness and resolvent parameters are `t epsilon` and `t theta`. Integrating the resulting two shell errors gives

\[
\|\Psi_{X,r}\|
\le\frac{2\varepsilon}{1-\theta}|X|\|W_X\|
          e^{-b_0(r-1)},\qquad r\ge1.
\tag{ST34}
\]

The support count of Section 5 applies without change. Put

\[
C_{a,R}^{\rm nl}:=A_{a,R}K_{a-a'}+B_{a,R}.
\]

Since `theta<=1/2`, (ST34) and the radius-zero estimate yield

\[
\boxed{
\begin{aligned}
\|\mathcal N(W)\|_{a/8}
&\le\left(A_{a,R}K_{a-a'}
          +\frac{B_{a,R}}{2(1-\theta)}\right)\varepsilon^2\\
&\le C_{a,R}^{\rm nl}\varepsilon^2.
\end{aligned}}
\tag{ST35}
\]

The norm refers to the explicit labelled representation just constructed, with record-independent scalars handled as before. This is a bound on the complete nonlinear action correction, rather than a finite-order truncation with an unestimated remainder.

### 9.2 Difference of two nonlinear remainders

For `W^(0),W^(1)` of norm at most `epsilon`, set `Delta W=W^(1)-W^(0)` and `delta=||Delta W||_a`. Differentiate along the segment `W_t=W^(0)+t Delta W` as in (ST17), and subtract the product expectation of `Delta W`. In the radius-zero term, the comparison with the product system now has discrepancy at most `epsilon`, giving a bound `2 epsilon |X| ||Delta W_X||`. The radius shells are exactly those in (ST19). Therefore the exact nonlinear action difference has an interaction representation satisfying

\[
\boxed{
\begin{aligned}
\|\mathcal N(W^{(1)})-\mathcal N(W^{(0)})\|_{a/8}
&\le\left(2A_{a,R}K_{a-a'}
           +\frac{B_{a,R}}{1-\theta}\right)\varepsilon\delta\\
&\le2C_{a,R}^{\rm nl}\varepsilon\delta.
\end{aligned}}
\tag{ST36}
\]

As in (ST21), the difference estimate means that the effective action difference has the displayed controlled representation. It does not claim that subtracting arbitrary, separately chosen gauge representations gives the same norm. In finite volume the identities are literal identities of log weights modulo scalars; Section 5.1 passes their relative energies to the infinite specification.

### 9.3 Linearized rescaled map

Write `G_b` for the exact regrouping of Section 6. For `R=1` and `b>=8`, the complete coarse action has the expansion

\[
\boxed{
\begin{aligned}
\mathscr T_b(H_0+W)
 &=G_bH_0'+G_b\mathcal L_{H_0,A}(W)
                         +G_b\mathcal N(W),\\
\|G_b\mathcal N(W)\|_a
 &\le e^a b^3 C_{a,1}^{\rm nl}\|W\|_a^2.
\end{aligned}}
\tag{ST37}
\]

Thus the derivative in the weak-remainder direction at zero is explicitly the conditional product average, followed by regrouping. Its nonlinear error is quadratically controlled in the same restored diameter exponent. For the actual separator input this nonlinear norm is at most `C m^6 exp(-2cm)`, while the linear image is of order `m^3 exp(-cm)`.

The linear operator depends on the evolving strong core. No bound here places its norm below one, fixes its spectrum, or identifies a thermal, magnetic, or irrelevant eigenspace. Equation (ST37) gives a concrete linearization on which such a subsequent analysis could operate without discarding generated interactions.

