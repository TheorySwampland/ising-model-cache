# Sparse scalar decimation: pressure, entropy, and a singular critical window

Research note for Phase 2, session 5. Date: 2026-10-28 (America/Los_Angeles).
Input snapshot: `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
The root `AGENTS.md` and the complete session-5 `ENTRY.md` were read; other units were read only.

This is forward exploration, with complete elementary derivations below. It is not an independent audit or a claim of literature novelty. The exact scalar local orbit was already established in session 2, so this note does not claim it again. Its contribution is to locate the singularity of that orbit: the actual scalar laws become locally independent, with vanishing relative entropy per retained spin and uniformly vanishing pressure error at fixed coarse field, while retaining the entire leading singular magnetic pressure in a shrinking field window.

## 1. Input and notation

Let `mu` be the prescribed infinite-volume critical free-boundary nearest-neighbor Ising state on Z^3. Set

\[
 \eta_z=\sigma_{Lz},\qquad \nu_L=(\sigma\mapsto\eta)_*\mu,
 \qquad L\ge2,
 \tag{CS1}
\]

and let `pi` be the independent symmetric Rademacher law on the coarse lattice. The pressure per retained site is

\[
 p_L(t)=\lim_{n\to\infty}|C_n|^{-1}
 \log E_{\nu_L}\exp\left(t\sum_{z\in C_n}\eta_z\right).
 \tag{CS2}
\]

Its existence, its boundary convention, and the leading-pressure comparison were proved in session-2 `work/balaban-decimation-pressure.md`, BDP1--BDP18. In particular, with the original pressure increment `P(h)`,

\[
 P(h)\le L^{-3}p_L(L^3h)
 \le \left(\sqrt{P(h)}+
       \sqrt{29/(2\beta_c)}\,|h|L^{3/2}\right)^2.
 \tag{CS3}
\]

The published critical-continuity theorem gives `m*(beta_c)=0`. Define

\[
 r_L=\lfloor L/2\rfloor,\qquad
 \delta_L=\langle\sigma_0\rangle^+_{B_{r_L},\beta_c,0},
 \qquad b_L=\operatorname{arctanh}\delta_L.
 \tag{CS4}
\]

Here `B_r=[-r,r]^3 intersect Z^3`, with nearest-neighbor plus boundary conditions. Then `0<delta_L<1` and `delta_L -> 0`. The needed public input is Aizenman--Duminil-Copin--Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, Theorem 1.2 and Corollary 1.5, [primary manuscript](https://www.unige.ch/~duminil/publi/Ising3d.pdf), [arXiv](https://arxiv.org/abs/1311.1937). Their theorem includes the nearest-neighbor three-dimensional model and gives uniqueness at criticality. No rate for `delta_L` is assumed.

## 2. A uniform cavity-field bound from the original model

Fix a retained site `z`. Prescribe any subset of the other anchor spins and apply any finite real fields at any other anchor sites. In `Lz+B_(r_L)` there are no other retained sites. After removing the field at `Lz` itself, the original pair-model DLR kernel inside this box has zero interior field and arbitrary boundary spins. Ferromagnetic monotonicity sandwiches its central magnetization between its all-minus and all-plus values. Averaging over any boundary law preserves the sandwich:

\[
 \left|E[\eta_z\mid\text{any sparse record and other sparse fields}]\right|
       \le\delta_L.
 \tag{CS5}
\]

The statement applies to partially revealed records as well as full ones. It is therefore stronger for the present purpose than a statement about one selected version of the effective Hamiltonian. It uses the original nearest-neighbor lift and does not apply a two-body theorem to the generated many-body action.

If a field `t_z` is also inserted at the current anchor, its conditional law has the form

\[
 q_{z}(s\mid\mathcal H)
 =\frac{e^{(t_z+u_z(\mathcal H))s}}{2\cosh(t_z+u_z(\mathcal H))},
 \qquad s=\pm1,\qquad |u_z(\mathcal H)|\le b_L.
 \tag{CS6}
\]

This remains true when unrevealed anchors have arbitrary signed fields: they are outside the displayed original box. The record `H` can contain earlier reveals in a chain rule. The uniform bound is independent of the total number and magnitudes of the sparse fields.

## 3. Complete finite-window entropy estimates

Let `A` be any finite coarse set, `N=|A|`. Write `nu_(L,A)` and `pi_A` for its two marginals. Define

\[
 d(\delta)=\frac{1+\delta}{2}\log(1+\delta)
             +\frac{1-\delta}{2}\log(1-\delta).
 \tag{CS7}
\]

Chain-rule conditionals for `nu_(L,A)` have means `m_i` with `|m_i|<=delta_L`. Relative to a fair spin their entropy cost is exactly `d(m_i)`. Since `d` is even and increasing on `[0,1)`, the chain rule gives

\[
 \boxed{D(\nu_{L,A}\Vert\pi_A)\le N d(\delta_L).}
 \tag{CS8}
\]

For the reverse direction the cost of a fair spin against a spin with mean `m_i` is `-(1/2)log(1-m_i^2)`. Consequently

\[
 \boxed{D(\pi_A\Vert\nu_{L,A})
       \le-\frac N2\log(1-\delta_L^2),\qquad
 D_{\rm sym}(\nu_{L,A},\pi_A)
       \le N\delta_L\operatorname{arctanh}\delta_L.}
 \tag{CS9}
\]

The identity used in the last inequality is
`d(delta) - (1/2)log(1-delta^2) = delta arctanh(delta)`.
Thus both specific relative entropies are `O(delta_L^2)`, tending to zero. Moreover,

\[
 \|\nu_{L,A}-\pi_A\|_{\rm TV}
 \le\frac12\sqrt{N\delta_L\operatorname{arctanh}\delta_L}.
 \tag{CS10}
\]

In particular every window with `N delta_L^2 -> 0` is asymptotically indistinguishable in total variation from independent spins.

There is an all-source variant. For arbitrary real `t=(t_z:z in A)`, tilt `nu_(L,A)` by `exp(sum t_z eta_z)` and denote the result `nu_(L,A)^t`. Let `pi_A^t` be the independent product with spin means `tanh(t_z)`. By (CS6), each chain conditional has natural parameter differing from `t_z` by at most `b_L`. For `A(s)=log(2 cosh s)`, `0<=A''<=1`; the Bernoulli relative entropy is the corresponding Bregman divergence, hence at most half the squared parameter difference. Applying both chain rules yields

\[
 \boxed{D(\nu_{L,A}^t\Vert\pi_A^t)\le\tfrac12Nb_L^2,
 \qquad D(\pi_A^t\Vert\nu_{L,A}^t)\le\tfrac12Nb_L^2.}
 \tag{CS11}
\]

No small-field hypothesis is needed for this finite-window statement. It does not claim small total entropy on a macroscopic window containing arbitrarily many anchors.

## 4. The exact pressure is uniformly close to the product pressure

For `t>=0`, the finite-source expansion and GKS positivity give

\[
 E_{\nu_L}e^{t\sum_{z\in A}\eta_z}\ge(\cosh t)^N.
 \tag{CS12}
\]

For the upper bound reveal the spins successively. By (CS5), the last conditional factor is at most `cosh(t)+delta_L sinh(t)`. Integrate it out and repeat. Spin-flip symmetry handles negative `t`. Thus

\[
 (\cosh t)^N
 \le E_{\nu_L}e^{t\sum_{z\in A}\eta_z}
 \le(\cosh t+\delta_L|\sinh t|)^N.
 \tag{CS13}
\]

Passing to the pressure gives the all-field theorem

\[
 \boxed{0\le p_L(t)-\log\cosh t
    \le\log(1+\delta_L\tanh|t|)
    \le\delta_L\min\{|t|,1\}.}
 \tag{CS14}
\]

In particular, `p_L -> log cosh` uniformly on the entire real field axis, with error at most `log(1+delta_L)`. This uniform absolute convergence gives no uniform control of derivatives at zero or of relative errors against a vanishing critical pressure.

## 5. Every finite decimation still has divergent susceptibility

Let `G(x)=E_mu sigma_0 sigma_x`. For `r in {0,...,L-1}^3`, GKS applied to the two monomials `sigma_0 sigma_(Lz+r)` and `sigma_(Lz+r) sigma_(Lz)` gives

\[
 G(Lz)\ge G(Lz+r)G(r).
 \tag{CS15}
\]

Every `G(r)>0`, for example by retaining one finite path. If the decimated susceptibility were finite, (CS15), summed over the finitely many residues, would make the original critical susceptibility finite. Therefore

\[
 \chi_{\mathrm{dec},L}=\sum_zG(Lz)=\infty
 \qquad\text{for every fixed }L.
 \tag{CS16}
\]

This uses the standard critical susceptibility divergence, also recalled in the cited Aizenman--Duminil-Copin--Sidoravicius manuscript, Section 1.3, Remark (ii). It does not require a claimed critical exponent.

For completeness the corresponding pressure statement needs no exchange of infinite-volume derivatives. Let `S_n=sum_(z in C_n) eta_z`. FKG on a tiling by translates of `C_n` gives

\[
 p_L(t)\ge |C_n|^{-1}\log E e^{tS_n},\qquad t\ge0.
 \tag{CS17}
\]

For each fixed `n`, the right side divided by `t^2` tends to `Var(S_n)/(2|C_n|)`. The latter tends to infinity with `n`, since

\[
 \frac{\operatorname{Var}S_n}{n^3}
 =\sum_{u\in\mathbb Z^3}
   \prod_{i=1}^3(1-|u_i|/n)_+\,G(Lu)
 \uparrow\chi_{\mathrm{dec},L}=\infty.
 \tag{CS18}
\]

It follows that

\[
 \boxed{\lim_{t\to0}p_L(t)/t^2=\infty
            \quad\text{for every fixed }L.}
 \tag{CS19}
\]

The two natural limits therefore do not commute:

\[
 \lim_{L\to\infty}\lim_{t\to0}\frac{p_L(t)}{t^2}=\infty,
 \qquad
 \lim_{t\to0}\lim_{L\to\infty}\frac{p_L(t)}{t^2}=\frac12.
 \tag{CS20}
\]

More quantitatively, if `t_L -> 0` and `delta_L/|t_L| -> 0`, (CS14) gives `p_L(t_L)/t_L^2 -> 1/2`. A sequence with `p_L(t_L)/t_L^2 -> infinity` must have `|t_L|/delta_L -> 0`. This last assertion follows directly from the upper bound `p_L(t)/t^2 <= 1/2 + delta_L/|t|`.

## 6. The source-preserving window lies inside the singular window

Let `h -> 0`, `L=L(h) -> infinity` be any integer schedule with

\[
 \varepsilon_h:=\frac{h^2L^3}{P(h)}\longrightarrow0,
 \qquad t_h=L^3h.
 \tag{CS21}
\]

The existing exact comparison (CS3) proves

\[
 p_L(t_h)=L^3P(h)[1+o(1)].
 \tag{CS22}
\]

By contrast the independent product pressure satisfies

\[
 \boxed{\frac{\log\cosh t_h}{p_L(t_h)}
       \le \frac{t_h^2}{2L^3P(h)}
       =\frac{\varepsilon_h}{2}\longrightarrow0.}
 \tag{CS23}
\]

Thus the actual model supplies an obstruction, rather than a toy example: its exact decimated marginals converge locally to the product law and have vanishing relative entropy density, while replacement by that product law loses asymptotically all of the leading singular pressure in the proven source-preserving window.

Combining the lower inequality in (CS3) with (CS14) also gives, for every positive `h`,

\[
 \boxed{\delta_L\ge\frac{P(h)}h-\frac{L^3h}{2}.}
 \tag{CS24}
\]

Within (CS21), this reads
`delta_L >= (P(h)/h)(1-epsilon_h/2)`.
Critical magnetization continuity gives `P(h)/h -> 0`; hence
`t_h=epsilon_h P(h)/h -> 0` and `t_h/delta_L -> 0`.
The window in which the scalar source map retains critical pressure is necessarily inside the shrinking window in which fixed-field product-pressure convergence says nothing relatively useful.

The adopted original lower bound `P(h)>=A h^(4/3)` makes `L(h)=o(h^(-2/9))` sufficient for (CS21), as already recorded in BDP17. Optimizing (CS24) against that lower bound also yields the auxiliary bound `delta_L >= (2A/3)^(3/2)L^(-3/2)` for sufficiently large `L`; no sharpness claim is made for this weak rate.

## 7. Smooth source replacement and the coordinate decision

For microscopic coefficients `w_x`, let `W_z=sum_(x in B_z)w_x` be the cell-integrated anchor coefficient of session-2 SD2. Under the independent anchor law,

\[
 \log E_\pi e^{s\sum_zW_z\eta_z}
   =\sum_z\log\cosh(sW_z)
   \le\frac{s^2}{2}\sum_zW_z^2
   \le\frac{s^2}{2}L^3\sum_xw_x^2.
 \tag{CS25}
\]

Whenever the existing scalar source-flow error tends to zero, namely `L^3 sum w_x^2 -> 0`, the product surrogate source converges to zero in every fixed moment. Under the actual retained law, the same coupled source difference tends to zero in every fixed Lp norm by SD9--SD12. Transfer of its moments additionally uses uniform original-source moments; those are available at the pressure normalization. Thus if a nonzero original source tangent is established, the product surrogate necessarily loses it. This implication does not assert the currently open noncollapse premise.

At the pressure normalization `w_x=b_a f(ax)`, `b_a=P^(-1)(a^3)<=C a^(9/4)`, the product variance is at most `C_f a^(3/2)L^3`, and it tends to zero throughout `L=o(a^(-1/2))`. At a candidate fixed-power normalization, the corresponding bound is `C_f a^(3-2Delta)L^3`. These are the same budgets as the exact source-preservation theorem, not new unknown-exponent assumptions.

The independent Rademacher limit is itself non-Gaussian at a single site. The correct conclusion is therefore not that scalar decimation cannot have a “non-Gaussian fixed point” without qualification. The rigorous obstruction is to an interacting, nonproduct critical fixed point in local weak topology on this fixed single-spin alphabet. Any deterministic pointwise amplitude change with a tight one-site limit still has a product limit. To seek a critical interacting fixed point one must retain a growing coarse window in the observable coordinate, adopt collective block variables, or use a topology and rescaling that explicitly tracks the escaping interaction scale. The accompanying [scalar influence note](scalar-influence-escape.md) gives a quantitative lower bound for that escape through the actual influence matrix.

## 8. An actual Gaussian regime below the escaping influence scale

The influence analysis in the accompanying geometry memo uses the public critical pointwise infrared estimate

\[
 G(x)\le C_{\rm IR}/\|x\|_\infty,\qquad x\ne0.
 \tag{CS26}
\]

Its primary scope is recorded there; the displayed bound appears as (1.6) in Duminil-Copin--Panis, [arXiv:2404.05700](https://arxiv.org/abs/2404.05700). This subsection uses the original-state estimate only, not a bound for the full generated interaction.

Let `C_R={0,...,R-1}^3`, `N=R^3`, and

\[
 U_{L,R}=N^{-1/2}\sum_{z\in C_R}\eta_z,
 \qquad Q_{L,R}=\operatorname{Var}(U_{L,R})-1.
 \tag{CS27}
\]

GKS positivity and (CS26), followed by summation over cubic shells, give

\[
 0\le Q_{L,R}
 =N^{-1}\sum_{z\ne w\in C_R}G(L(z-w))
 \le 26C_{\rm IR}R^2/L.
 \tag{CS28}
\]

For every real `t`, the same GKS product expansion used in (CS12) bounds the moment generating function from below. GHS applied along the nonnegative source ray gives `log E exp(tU)<=t^2 Var(U)/2`; global spin flip treats negative `t`. Hence

\[
 \boxed{N\log\cosh(t/\sqrt N)
 \le\log E e^{tU_{L,R}}
 \le\tfrac12t^2(1+Q_{L,R}).}
 \tag{CS29}
\]

Therefore

\[
 \boxed{R\to\infty,\quad R^2/L\to0
 \quad\Longrightarrow\quad
 U_{L,R}\ \Longrightarrow\ N(0,1),}
 \tag{CS30}
\]

with convergence of every moment. Indeed (CS29) gives convergence of the MGF on every compact real interval and a uniform exponential moment bound, which supplies both distribution convergence and uniform integrability of every power. This is a theorem for the actual critical sparse-spin law, not a replacement by independent spins.

There is also an explicit fourth-defect bound. GKS gives
`E U^4 >= 3-2/N`, while the fourth cumulant is nonpositive by GHS at the origin (or equivalently by comparing the fourth Taylor coefficient in its quadratic MGF bound). Thus

\[
 \boxed{0\le3-\frac{E U_{L,R}^4}{(E U_{L,R}^2)^2}
 \le\frac{2/R^3+6Q_{L,R}+3Q_{L,R}^2}
          {(1+Q_{L,R})^2}.}
 \tag{CS31}
\]

The same argument extends to Schwartz probes and joint moments without adding a signed-source GHS hypothesis. For a finite or absolutely summable real coefficient array `a`, put `v=sum a_z^2` and

\[
 Q_L(a)=\sum_{z\ne w}|a_z a_w|G(L(z-w)).
 \tag{CS32}
\]

If `max_z |a_z| -> 0`, `v -> v_*`, and `Q_L(a) -> 0`, GKS and GHS imply that the positive-weight sum with coefficients `|a_z|` has the same Gaussian limit and all moments as its independent counterpart. For any even `k`, expand the moments monomial by monomial. Whenever all multiplicities are even, both spin laws give exactly 1; otherwise the independent moment is zero and the Ising moment is nonnegative. Consequently

\[
 \left|E_{\nu_L}\Big(\sum_z a_z\eta_z\Big)^k
       -E_\pi\Big(\sum_z a_z\eta_z\Big)^k\right|
 \le E_{\nu_L}\Big(\sum_z |a_z|\eta_z\Big)^k
       -E_\pi\Big(\sum_z |a_z|\eta_z\Big)^k
 \longrightarrow0.
 \tag{CS33}
\]

Odd moments vanish. The independent triangular array tends to `N(0,v_*)`, so (CS33) proves the signed statement and, by polarization, mixed-moment convergence.

For `a_z=R^(-3/2)f(z/R)`, `f` Schwartz, split the sum (CS32) at `||z-w||_infinity=R`. The near part is at most `C R^2 sum a_z^2/L`; the far part is at most `C (sum |a_z|)^2/(LR)`. The lattice sums of a Schwartz function therefore give

\[
 Q_L(a)\le C_f R^2/L,\qquad
 \sum_z a_z^2\longrightarrow\int_{\mathbb R^3}f(x)^2\,dx.
 \tag{CS34}
\]

It follows that the sparse fields

\[
 W_{L,R}(f)=R^{-3/2}\sum_z f(z/R)\sigma_{Lz}
 \tag{CS35}
\]

converge, when `R->infinity` and `R^2/L->0`, in every finite-dimensional distribution and every mixed moment to Gaussian white noise, with covariance `int f g`. No full distribution-space tightness theorem is claimed here because the finite-dimensional/moment statement already establishes the relevant coordinate obstruction.

This is a one-sided sufficient Gaussian regime. It does **not** prove that `R` of order `sqrt(L)` is the actual crossover, that a non-Gaussian regime exists above it, or that any critical exponent has been found. The source normalization in (CS35) is distinct from the original source-preserving normalization of Section 7. Together with the [scalar influence note](scalar-influence-escape.md), it shows that both the significant influence and any possible collective non-Gaussian response must be sought beyond these sub-`sqrt(L)` coarse windows.

## Source record

* Exact model and scope: session-5 `input/problem.md`, `input/direction.md` at the input snapshot.
* Existing actual scalar law and source map: session-2 [balaban-scalar-decimation.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md), SD1--SD18.
* Existing magnetic pressure comparison: session-2 [balaban-decimation-pressure.md](https://github.com/TheorySwampland/ising-model-cache/blob/9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md), BDP1--BDP18.
* Public critical continuity and uniqueness: Aizenman--Duminil-Copin--Sidoravicius, above, Theorem 1.2 and Corollary 1.5. Its Section 1.3 also recalls critical susceptibility divergence.
* Duminil-Copin--Panis, [arXiv:2404.05700](https://arxiv.org/abs/2404.05700), (1.6), for the pointwise infrared bound used in (CS26). The [scalar influence note](scalar-influence-escape.md) records the source check and the associated influence-escape theorem.
* (CS5)--(CS35), except explicitly attributed inputs, are deductions written here. The proofs use original-model DLR monotonicity, GKS/FKG/GHS, entropy chain rules, and the displayed existing pressure/source estimates. No conditional covariance theorem for a generated many-body Hamiltonian is assumed.

